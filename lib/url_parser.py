"""LinkedIn URL parser.

Converts public LinkedIn post and comment URLs into the URN forms
the LinkedIn API (and Publora) expect.

Supported inputs:
  1. Activity post  : https://www.linkedin.com/posts/{slug}-activity-{id}-{suffix}
  2. Share post     : https://www.linkedin.com/posts/{slug}-share-{id}-{suffix}
  3. ugcPost        : https://www.linkedin.com/feed/update/urn:li:ugcPost:{id}/
  4. Comment URL    : any of the above with `?commentUrn=urn%3Ali%3Acomment%3A(...)`

Stdlib only.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, asdict
from typing import Optional
from urllib.parse import urlparse, parse_qs, unquote


# urn:li:comment:(activity:7268543210123456789,7268543210999999999)
_COMMENT_URN_RE = re.compile(
    r"urn:li:comment:\((?P<parent_type>\w+):(?P<parent_id>\d+),(?P<comment_id>\d+)\)"
)

# Tail of /posts/{slug}-{kind}-{id}-{suffix}
# kind is `activity` or `share`. The id is a long digit run.
# A trailing alphanumeric suffix may follow (LinkedIn fingerprint).
_POSTS_TAIL_RE = re.compile(
    r"-(?P<kind>activity|share)-(?P<id>\d{15,})(?:-[A-Za-z0-9_-]+)?/?$"
)

# /feed/update/urn:li:{type}:{id}
_FEED_UPDATE_RE = re.compile(
    r"/feed/update/urn:li:(?P<kind>activity|share|ugcPost):(?P<id>\d{15,})"
)


@dataclass
class ParsedURL:
    """Result of parsing a LinkedIn URL."""

    type: str               # "post" or "comment"
    urn: str                # primary URN (post_urn for posts, comment URN for comments)
    post_urn: str           # always populated — the parent post URN
    comment_id: Optional[str]   # only set when type == "comment"
    raw_url: str

    def to_dict(self) -> dict:
        return asdict(self)


class LinkedInURLParser:
    """Parse LinkedIn post / comment URLs into URN form."""

    def parse(self, url: str) -> ParsedURL:
        """Parse a LinkedIn URL.

        Raises:
            ValueError: if the URL does not match any known LinkedIn pattern.
        """
        if not url or not isinstance(url, str):
            raise ValueError("URL must be a non-empty string")

        parsed = urlparse(url.strip())
        path = parsed.path or ""
        query = parse_qs(parsed.query or "")

        post_urn = self._extract_post_urn(path)
        if post_urn is None:
            raise ValueError(f"Unrecognized LinkedIn URL: {url}")

        comment_match = self._extract_comment(query)
        if comment_match is not None:
            comment_urn, comment_id = comment_match
            return ParsedURL(
                type="comment",
                urn=comment_urn,
                post_urn=post_urn,
                comment_id=comment_id,
                raw_url=url,
            )

        return ParsedURL(
            type="post",
            urn=post_urn,
            post_urn=post_urn,
            comment_id=None,
            raw_url=url,
        )

    @staticmethod
    def _extract_post_urn(path: str) -> Optional[str]:
        """Pull a urn:li:{kind}:{id} string out of a LinkedIn URL path."""
        feed = _FEED_UPDATE_RE.search(path)
        if feed:
            return f"urn:li:{feed.group('kind')}:{feed.group('id')}"

        if path.startswith("/posts/"):
            tail = _POSTS_TAIL_RE.search(path)
            if tail:
                return f"urn:li:{tail.group('kind')}:{tail.group('id')}"

        return None

    @staticmethod
    def _extract_comment(query: dict) -> Optional[tuple[str, str]]:
        """If a commentUrn query param is present, return (full_urn, comment_id)."""
        raw = query.get("commentUrn") or query.get("dashCommentUrn")
        if not raw:
            return None

        decoded = unquote(raw[0])
        match = _COMMENT_URN_RE.search(decoded)
        if not match:
            return None

        # Normalize back to canonical comment URN form.
        canonical = (
            f"urn:li:comment:({match.group('parent_type')}:"
            f"{match.group('parent_id')},{match.group('comment_id')})"
        )
        return canonical, match.group("comment_id")


if __name__ == "__main__":
    # Quick smoke test — run: python lib/url_parser.py
    samples = [
        "https://www.linkedin.com/posts/vaibhav-kumar1805_data-ai-activity-7268543210123456789-AbCd/",
        "https://www.linkedin.com/posts/jane-doe_share-share-7449987654321098765-XyZ1/",
        "https://www.linkedin.com/feed/update/urn:li:ugcPost:7268543210123456789/",
        "https://www.linkedin.com/feed/update/urn:li:activity:7268543210123456789/"
        "?commentUrn=urn%3Ali%3Acomment%3A%28activity%3A7268543210123456789%2C7268543210999999999%29",
    ]
    parser = LinkedInURLParser()
    for s in samples:
        print(parser.parse(s).to_dict())
