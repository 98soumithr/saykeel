"""CLI entry point for the France Google Maps store scraper."""
from __future__ import annotations

import argparse
import asyncio
import logging

import httpx

from scraper.config import (
    CATEGORIES,
    CITIES,
    PARTIAL_SAVE_EVERY,
    USER_AGENT,
    WEBSITE_TIMEOUT_SECONDS,
)
from scraper.email_scraper import find_email_for_site
from scraper.maps_scraper import StoreListing, collect_listings
from scraper.utils import append_csv, csv_path, ensure_dirs, setup_logging, write_csv


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Scrape French retail stores from Google Maps.")
    parser.add_argument(
        "--city",
        choices=[c.lower() for c in CITIES],
        help="Restrict run to a single city.",
    )
    category_keys = [c.key for c in CATEGORIES]
    parser.add_argument(
        "--category",
        choices=category_keys,
        help="Restrict run to a single category.",
    )
    parser.add_argument("--headed", action="store_true", help="Watch the browser (debug).")
    parser.add_argument("--skip-emails", action="store_true", help="Skip the website email pass.")
    parser.add_argument(
        "--insecure",
        action="store_true",
        help="Ignore TLS errors (only for trusted/sandboxed networks; off by default).",
    )
    return parser.parse_args()


def _select_cities(arg: str | None) -> list[str]:
    if not arg:
        return CITIES
    for c in CITIES:
        if c.lower() == arg.lower():
            return [c]
    raise SystemExit(f"Unknown city: {arg}")


def _select_categories(arg: str | None) -> list[tuple[str, str]]:
    pool = CATEGORIES if not arg else [c for c in CATEGORIES if c.key == arg]
    if not pool:
        raise SystemExit(f"Unknown category: {arg}")
    return [(c.key, c.query) for c in pool]


async def _enrich_emails(
    listings: list[StoreListing], logger: logging.Logger, *, insecure: bool = False
) -> None:
    targets = [l for l in listings if l.website]
    if not targets:
        logger.info("No websites to crawl for emails")
        return
    logger.info("Crawling %d websites for emails", len(targets))
    async with httpx.AsyncClient(
        timeout=WEBSITE_TIMEOUT_SECONDS,
        follow_redirects=True,
        verify=not insecure,
        headers={"User-Agent": USER_AGENT, "Accept-Language": "fr-FR,fr;q=0.9"},
    ) as client:
        for listing in targets:
            try:
                email, kind = await find_email_for_site(listing.website, client=client, logger=logger)
                listing.email = email
                listing.email_type = kind
                logger.info("Email %s for %s -> %s", kind, listing.name, email or "—")
            except Exception as exc:
                logger.warning("Email lookup failed for %s: %s", listing.website, exc)


async def _run(args: argparse.Namespace) -> None:
    ensure_dirs()
    logger = setup_logging()
    cities = _select_cities(args.city)
    categories = _select_categories(args.category)

    out_path = csv_path()
    saved = 0
    buffer: list[StoreListing] = []

    def on_batch(batch: list[StoreListing]) -> None:
        nonlocal saved
        buffer.extend(batch)
        if len(buffer) - saved >= PARTIAL_SAVE_EVERY:
            append_csv(out_path, [l.to_row() for l in buffer[saved:]])
            saved = len(buffer)
            logger.info("Partial save: %d rows -> %s", saved, out_path)

    listings = await collect_listings(
        cities=cities,
        categories=categories,
        headed=args.headed,
        insecure=args.insecure,
        logger=logger,
        on_batch=on_batch,
    )

    if not args.skip_emails:
        await _enrich_emails(listings, logger, insecure=args.insecure)

    write_csv(out_path, [l.to_row() for l in listings])
    logger.info("Done. %d listings written to %s", len(listings), out_path)


def main() -> None:
    args = _parse_args()
    asyncio.run(_run(args))


if __name__ == "__main__":
    main()
