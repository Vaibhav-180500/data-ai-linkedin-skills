"""Asset uploader.

Uploads a local file (MP4, PNG, PDF, ...) and returns a public HTTPS URL.

Backend auto-detection (in order):
  1. Cloudflare R2  — if CLOUDFLARE_R2_ACCESS_KEY + SECRET_KEY + BUCKET + ENDPOINT are set.
  2. Vercel Blob    — if VERCEL_TOKEN is set.
  3. Disabled       — prints a warning and returns None so the rest of the pipeline keeps moving.

R2 public URLs:
  R2 buckets aren't publicly readable by default. Set CLOUDFLARE_R2_PUBLIC_URL
  to the public base (custom domain or `https://pub-<accountid>.r2.dev`)
  the bucket is exposed under. Without it the uploader still uploads but
  returns the s3-style endpoint URL with a warning.

`boto3` is imported lazily so installs without the R2 backend still work.
"""

from __future__ import annotations

import mimetypes
import os
import uuid
from pathlib import Path
from typing import Optional

import requests
from dotenv import load_dotenv

load_dotenv()


REQUEST_TIMEOUT_SECONDS = 60


class AssetUploader:
    """Upload local files to whichever backend is configured."""

    def __init__(self) -> None:
        self.backend = self._detect_backend()

    # ── Public ────────────────────────────────────────────────────────

    def upload(self, local_path: str | Path, key: Optional[str] = None) -> Optional[str]:
        """Upload a local file. Returns the public HTTPS URL or None.

        Args:
            local_path: path to a file on disk.
            key: optional remote object key / pathname. Defaults to a
                random `uuid4()` plus the original suffix.
        """
        path = Path(local_path)
        if not path.is_file():
            raise FileNotFoundError(f"No such file: {path}")

        if self.backend is None:
            print(
                "[upload_asset] No upload backend configured "
                "(set CLOUDFLARE_R2_* or VERCEL_TOKEN). "
                "Skipping upload — returning None."
            )
            return None

        remote_key = key or f"{uuid.uuid4().hex}{path.suffix}"
        content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"

        if self.backend == "r2":
            return _upload_r2(path, remote_key, content_type)
        if self.backend == "vercel":
            return _upload_vercel(path, remote_key, content_type)

        # Defensive: detection said yes, dispatch said no.
        raise RuntimeError(f"Unhandled backend: {self.backend}")

    # ── Internal ──────────────────────────────────────────────────────

    @staticmethod
    def _detect_backend() -> Optional[str]:
        r2_keys = (
            "CLOUDFLARE_R2_ACCESS_KEY",
            "CLOUDFLARE_R2_SECRET_KEY",
            "CLOUDFLARE_R2_BUCKET",
            "CLOUDFLARE_R2_ENDPOINT",
        )
        if all(os.getenv(k) for k in r2_keys):
            return "r2"
        if os.getenv("VERCEL_TOKEN"):
            return "vercel"
        return None


# ── R2 backend ────────────────────────────────────────────────────────


def _upload_r2(path: Path, key: str, content_type: str) -> str:
    """Upload to Cloudflare R2 via the S3-compatible API."""
    try:
        import boto3  # lazy: only required when R2 is actually used
    except ImportError as exc:
        raise RuntimeError(
            "boto3 is required for the R2 backend. Install it: pip install boto3"
        ) from exc

    bucket = os.environ["CLOUDFLARE_R2_BUCKET"]
    endpoint = os.environ["CLOUDFLARE_R2_ENDPOINT"]
    public_base = os.getenv("CLOUDFLARE_R2_PUBLIC_URL", "").rstrip("/")

    client = boto3.client(
        "s3",
        endpoint_url=endpoint,
        aws_access_key_id=os.environ["CLOUDFLARE_R2_ACCESS_KEY"],
        aws_secret_access_key=os.environ["CLOUDFLARE_R2_SECRET_KEY"],
        region_name="auto",
    )

    with path.open("rb") as fh:
        client.put_object(
            Bucket=bucket,
            Key=key,
            Body=fh,
            ContentType=content_type,
        )

    if public_base:
        return f"{public_base}/{key}"

    print(
        "[upload_asset] CLOUDFLARE_R2_PUBLIC_URL not set — returning the S3 endpoint URL. "
        "Add a public R2 domain (custom or pub-*.r2.dev) for a real public link."
    )
    return f"{endpoint.rstrip('/')}/{bucket}/{key}"


# ── Vercel Blob backend ───────────────────────────────────────────────


def _upload_vercel(path: Path, key: str, content_type: str) -> str:
    """Upload to Vercel Blob via the public REST API."""
    token = os.environ["VERCEL_TOKEN"]
    url = f"https://blob.vercel-storage.com/{key}"
    with path.open("rb") as fh:
        resp = requests.put(
            url,
            headers={
                "Authorization": f"Bearer {token}",
                "x-api-version": "7",
                "x-content-type": content_type,
                "x-add-random-suffix": "0",
            },
            data=fh,
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
    resp.raise_for_status()
    payload = resp.json()
    public_url = payload.get("url")
    if not public_url:
        raise RuntimeError(f"Vercel Blob upload returned no url: {payload}")
    return public_url
