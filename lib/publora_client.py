"""Publora REST API client.

Thin wrapper around Publora's HTTP API for posting LinkedIn content,
scheduling first-comment links, and adding reactions.

Behaviour:
  * Reads `PUBLORA_API_KEY` from the environment (loads `.env` if present).
  * If the key is missing, every method runs in **draft mode**: the payload
    is pretty-printed to stdout and a mock response dict is returned. This
    keeps the rest of the pipeline working out of the box.
  * Reaction names are normalised — callers can pass the human-friendly
    `INSIGHTFUL`, but the API receives LinkedIn's canonical `INTEREST`.
  * Scheduled comments default to ~90s in the future so LinkedIn's feed
    has time to surface the parent post first.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Any, Optional

import requests
from dotenv import load_dotenv

load_dotenv()


PUBLORA_BASE_URL = os.getenv("PUBLORA_BASE_URL", "https://api.publora.com/v1")
DEFAULT_COMMENT_DELAY_SECONDS = 90
REQUEST_TIMEOUT_SECONDS = 30

# LinkedIn renamed INSIGHTFUL → INTEREST in 2024. Callers can use either name.
REACTION_ALIASES: dict[str, str] = {
    "INSIGHTFUL": "INTEREST",
    "LIKE": "LIKE",
    "PRAISE": "PRAISE",
    "EMPATHY": "EMPATHY",
    "INTEREST": "INTEREST",
    "APPRECIATION": "APPRECIATION",
    "ENTERTAINMENT": "ENTERTAINMENT",
}


@dataclass
class PubloraResponse:
    """Normalised response wrapping either a real or draft-mode result."""

    ok: bool
    drafted: bool          # True when no API key was set
    status_code: Optional[int]
    data: dict[str, Any]


class PubloraClient:
    """Client for Publora's posting and engagement endpoints."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: str = PUBLORA_BASE_URL,
    ) -> None:
        self.api_key = api_key or os.getenv("PUBLORA_API_KEY")
        self.base_url = base_url.rstrip("/")
        self._session = requests.Session()
        if self.api_key:
            self._session.headers.update(
                {
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                }
            )

    @property
    def is_live(self) -> bool:
        """True when an API key is configured. False = draft-only mode."""
        return bool(self.api_key)

    # ── Public methods ────────────────────────────────────────────────

    def post_text(
        self,
        text: str,
        schedule_at: Optional[datetime] = None,
        first_comment: Optional[str] = None,
    ) -> PubloraResponse:
        """Publish or schedule a LinkedIn text post.

        Args:
            text: post body (LinkedIn caps at 3000 chars).
            schedule_at: optional UTC datetime; if None the post is published immediately.
            first_comment: optional first-comment text — typically the link.
        """
        payload: dict[str, Any] = {"channel": "linkedin", "text": text}
        if schedule_at is not None:
            payload["scheduledAt"] = _to_iso(schedule_at)
        if first_comment:
            payload["firstComment"] = first_comment
        return self._request("POST", "/posts", payload)

    def post_comment(
        self,
        post_urn: str,
        text: str,
        schedule_at: Optional[datetime] = None,
    ) -> PubloraResponse:
        """Comment on a LinkedIn post.

        Args:
            post_urn: parent post URN (e.g. `urn:li:activity:7268...`).
            text: comment body.
            schedule_at: optional UTC datetime. Defaults to ~90s from now so the
                parent post has time to surface in the feed first.
        """
        if schedule_at is None:
            schedule_at = datetime.now(timezone.utc) + timedelta(
                seconds=DEFAULT_COMMENT_DELAY_SECONDS
            )
        payload = {
            "channel": "linkedin",
            "postUrn": post_urn,
            "text": text,
            "scheduledAt": _to_iso(schedule_at),
        }
        return self._request("POST", "/comments", payload)

    def react(self, post_urn: str, reaction: str = "LIKE") -> PubloraResponse:
        """Add a reaction to a LinkedIn post.

        `INSIGHTFUL` is silently mapped to LinkedIn's canonical `INTEREST`.
        """
        canonical = REACTION_ALIASES.get(reaction.upper())
        if canonical is None:
            raise ValueError(
                f"Unknown reaction '{reaction}'. "
                f"Valid: {sorted(REACTION_ALIASES)}"
            )
        payload = {
            "channel": "linkedin",
            "postUrn": post_urn,
            "reaction": canonical,
        }
        return self._request("POST", "/reactions", payload)

    # ── Internal ──────────────────────────────────────────────────────

    def _request(self, method: str, path: str, payload: dict[str, Any]) -> PubloraResponse:
        if not self.is_live:
            return _draft_response(method, path, payload)

        url = f"{self.base_url}{path}"
        resp = self._session.request(
            method, url, data=json.dumps(payload), timeout=REQUEST_TIMEOUT_SECONDS
        )
        try:
            data = resp.json()
        except ValueError:
            data = {"raw": resp.text}
        return PubloraResponse(
            ok=resp.ok,
            drafted=False,
            status_code=resp.status_code,
            data=data,
        )


# ── Helpers ───────────────────────────────────────────────────────────


def _to_iso(dt: datetime) -> str:
    """Return an RFC 3339 / ISO 8601 string in UTC with a `Z` suffix."""
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    else:
        dt = dt.astimezone(timezone.utc)
    return dt.isoformat(timespec="seconds").replace("+00:00", "Z")


def _draft_response(method: str, path: str, payload: dict[str, Any]) -> PubloraResponse:
    """Print a draft envelope to stdout and return a mock response."""
    print("─" * 60)
    print(f"[publora draft] {method} {path}  (PUBLORA_API_KEY not set)")
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    print("─" * 60)
    return PubloraResponse(
        ok=True,
        drafted=True,
        status_code=None,
        data={"draft": True, "payload": payload},
    )
