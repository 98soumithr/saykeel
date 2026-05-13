"""Fetch a store's website and extract emails from likely contact pages."""
from __future__ import annotations

import logging
import re
from urllib.parse import urljoin, urlparse

import httpx
from bs4 import BeautifulSoup

from .config import (
    EMAIL_PATHS,
    GENERIC_EMAIL_PREFIXES,
    USER_AGENT,
    WEBSITE_TIMEOUT_SECONDS,
)


EMAIL_REGEX = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
IMAGE_EMAIL_NOISE = re.compile(r"\.(png|jpg|jpeg|gif|svg|webp|ico)$", re.IGNORECASE)


def _normalize_base(url: str) -> str | None:
    if not url:
        return None
    parsed = urlparse(url if "://" in url else f"https://{url}")
    if not parsed.netloc:
        return None
    return f"{parsed.scheme or 'https'}://{parsed.netloc}"


def _classify(email: str) -> str:
    lowered = email.lower()
    for prefix in GENERIC_EMAIL_PREFIXES:
        if lowered.startswith(prefix):
            return "generic"
    return "direct"


def _extract_emails(html: str) -> list[str]:
    found: list[str] = []
    seen: set[str] = set()

    soup = BeautifulSoup(html, "html.parser")
    for a in soup.select('a[href^="mailto:"]'):
        href = a.get("href", "")
        candidate = href.split(":", 1)[1].split("?", 1)[0].strip()
        if candidate and candidate.lower() not in seen:
            found.append(candidate)
            seen.add(candidate.lower())

    for match in EMAIL_REGEX.findall(html):
        if IMAGE_EMAIL_NOISE.search(match):
            continue
        if match.lower() in seen:
            continue
        found.append(match)
        seen.add(match.lower())
    return found


async def find_email_for_site(
    website: str,
    *,
    client: httpx.AsyncClient | None = None,
    logger: logging.Logger | None = None,
) -> tuple[str, str]:
    """Return (email, email_type). email_type is direct/generic/not_found."""
    base = _normalize_base(website)
    if not base:
        return ("", "not_found")

    owns_client = client is None
    if client is None:
        client = httpx.AsyncClient(
            timeout=WEBSITE_TIMEOUT_SECONDS,
            follow_redirects=True,
            headers={"User-Agent": USER_AGENT, "Accept-Language": "fr-FR,fr;q=0.9"},
        )

    direct: str | None = None
    generic: str | None = None
    try:
        for path in EMAIL_PATHS:
            url = urljoin(base + "/", path.lstrip("/"))
            try:
                resp = await client.get(url)
            except Exception as exc:
                if logger:
                    logger.debug("Fetch failed %s: %s", url, exc)
                continue
            if resp.status_code >= 400 or not resp.text:
                continue
            for email in _extract_emails(resp.text):
                kind = _classify(email)
                if kind == "direct" and direct is None:
                    direct = email
                elif kind == "generic" and generic is None:
                    generic = email
                if direct:
                    break
            if direct:
                break
    finally:
        if owns_client:
            await client.aclose()

    if direct:
        return (direct, "direct")
    if generic:
        return (generic, "generic")
    return ("", "not_found")
