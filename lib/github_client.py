"""GitHub repository fetcher.

Reads metadata + README content for a public GitHub repo and returns it
as a flat dict suitable for feeding into a LinkedIn post draft.

Behaviour:
  * `GITHUB_TOKEN` is optional — public repos work unauthenticated, but
    rate limits jump from 60/hour to 5000/hour when a token is set.
  * Network or 404 errors raise `GitHubFetchError` with a useful message.
"""

from __future__ import annotations

import base64
import os
import re
from typing import Any, Optional
from urllib.parse import urlparse

import requests
from dotenv import load_dotenv

load_dotenv()


GITHUB_API = "https://api.github.com"
REQUEST_TIMEOUT_SECONDS = 30

# Strip trailing `.git`, `/tree/...`, `/blob/...`, anchors, query strings.
_PATH_RE = re.compile(r"^/(?P<owner>[^/]+)/(?P<repo>[^/]+?)(?:\.git)?(?:/.*)?$")


class GitHubFetchError(RuntimeError):
    """Raised when a repo can't be fetched (404, network, auth)."""


class GitHubClient:
    """Minimal GitHub REST client for repo metadata + README."""

    def __init__(self, token: Optional[str] = None) -> None:
        self.token = token or os.getenv("GITHUB_TOKEN")
        self._session = requests.Session()
        self._session.headers.update(
            {
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
            }
        )
        if self.token:
            self._session.headers["Authorization"] = f"Bearer {self.token}"

    def fetch_repo(self, url: str) -> dict[str, Any]:
        """Fetch metadata + README for a GitHub repo URL.

        Returns a dict with keys:
            owner, repo, name, full_name, description, language, stars,
            topics, html_url, default_branch, readme

        Raises:
            ValueError: URL is not a github.com repo URL.
            GitHubFetchError: API call failed.
        """
        owner, repo = self._parse_url(url)
        meta = self._get(f"/repos/{owner}/{repo}")
        readme = self._fetch_readme(owner, repo)

        return {
            "owner": owner,
            "repo": repo,
            "name": meta.get("name", repo),
            "full_name": meta.get("full_name", f"{owner}/{repo}"),
            "description": meta.get("description") or "",
            "language": meta.get("language") or "",
            "stars": int(meta.get("stargazers_count") or 0),
            "topics": list(meta.get("topics") or []),
            "html_url": meta.get("html_url", url),
            "default_branch": meta.get("default_branch", "main"),
            "readme": readme,
        }

    # ── Internal ──────────────────────────────────────────────────────

    @staticmethod
    def _parse_url(url: str) -> tuple[str, str]:
        if not url:
            raise ValueError("URL must be a non-empty string")
        parsed = urlparse(url.strip())
        if parsed.netloc and "github.com" not in parsed.netloc:
            raise ValueError(f"Not a github.com URL: {url}")
        match = _PATH_RE.match(parsed.path or url)
        if not match:
            raise ValueError(f"Could not parse owner/repo from URL: {url}")
        return match.group("owner"), match.group("repo")

    def _get(self, path: str) -> dict[str, Any]:
        resp = self._session.get(
            f"{GITHUB_API}{path}", timeout=REQUEST_TIMEOUT_SECONDS
        )
        if resp.status_code == 404:
            raise GitHubFetchError(f"Not found: {path}")
        if resp.status_code == 403 and "rate limit" in resp.text.lower():
            raise GitHubFetchError(
                "GitHub rate limit hit. Set GITHUB_TOKEN to raise the limit to 5000/hr."
            )
        if not resp.ok:
            raise GitHubFetchError(
                f"GitHub API error {resp.status_code} on {path}: {resp.text[:200]}"
            )
        return resp.json()

    def _fetch_readme(self, owner: str, repo: str) -> str:
        """Return decoded README text. Empty string if the repo has no README."""
        try:
            payload = self._get(f"/repos/{owner}/{repo}/readme")
        except GitHubFetchError as exc:
            if "Not found" in str(exc):
                return ""
            raise

        encoding = payload.get("encoding", "base64")
        content = payload.get("content", "") or ""
        if encoding == "base64":
            return base64.b64decode(content).decode("utf-8", errors="replace")
        return content
