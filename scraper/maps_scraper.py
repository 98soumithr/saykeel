"""Google Maps scraper using Playwright.

Two-pass design:
- collect_listings() handles cookie consent, runs the search, scrolls the results
  panel, clicks each listing, and harvests fields from the side panel.
"""
from __future__ import annotations

import asyncio
import logging
import re
from dataclasses import dataclass, field
from typing import Optional

from playwright.async_api import (
    BrowserContext,
    Page,
    TimeoutError as PlaywrightTimeout,
    async_playwright,
)

from .config import (
    ACTION_DELAY_RANGE,
    CAPTCHA_PAUSE_SECONDS,
    GOOGLE_MAPS_URL,
    LOCALE,
    MAX_SCROLL_NO_CHANGE,
    PAGE_TIMEOUT_MS,
    QUERY_DELAY_RANGE,
    TIMEZONE,
    USER_AGENT,
    build_query,
)
from .utils import dedup_key, now_iso, random_delay


PHONE_REGEX = re.compile(r"\+?\d[\d\s().\-]{6,}\d")


@dataclass
class StoreListing:
    name: str = ""
    phone: str = ""
    address: str = ""
    website: str = ""
    city: str = ""
    category: str = ""
    google_maps_url: str = ""
    email: str = ""
    email_type: str = "not_found"
    scraped_at: str = field(default_factory=now_iso)

    def to_row(self) -> dict:
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "email_type": self.email_type,
            "address": self.address,
            "website": self.website,
            "city": self.city,
            "category": self.category,
            "google_maps_url": self.google_maps_url,
            "scraped_at": self.scraped_at,
        }


async def _accept_cookie_consent(page: Page, logger: logging.Logger) -> None:
    """Click 'Tout accepter' (or equivalent) on the French consent screen."""
    candidates = [
        'button:has-text("Tout accepter")',
        'button:has-text("Tout refuser")',
        'button[aria-label*="Tout accepter" i]',
        'button[aria-label*="Accept all" i]',
        'form[action*="consent"] button',
    ]
    for selector in candidates:
        try:
            btn = page.locator(selector).first
            await btn.wait_for(state="visible", timeout=3_000)
            await btn.click()
            logger.info("Cookie consent accepted via %s", selector)
            await random_delay(*ACTION_DELAY_RANGE)
            return
        except PlaywrightTimeout:
            continue
        except Exception as exc:
            logger.debug("Consent selector %s failed: %s", selector, exc)
            continue
    logger.info("No cookie consent dialog detected")


async def _detect_captcha(page: Page) -> bool:
    try:
        content = await page.content()
    except Exception:
        return False
    needles = ("recaptcha", "/sorry/", "unusual traffic", "trafic inhabituel")
    return any(n in content.lower() for n in needles)


async def _run_search(page: Page, query: str, logger: logging.Logger) -> None:
    search_box = page.locator('input#searchboxinput, input[name="q"]').first
    await search_box.wait_for(state="visible", timeout=PAGE_TIMEOUT_MS)
    await search_box.click()
    await search_box.fill("")
    await search_box.type(query, delay=40)
    await page.keyboard.press("Enter")
    logger.info("Submitted query: %s", query)
    await random_delay(*ACTION_DELAY_RANGE)


async def _results_panel(page: Page) -> Optional[object]:
    """Locate the scrollable list of results on the left side."""
    try:
        await page.wait_for_selector('div[role="feed"]', timeout=PAGE_TIMEOUT_MS)
    except PlaywrightTimeout:
        return None
    return page.locator('div[role="feed"]').first


async def _scroll_results(page: Page, logger: logging.Logger) -> None:
    panel = await _results_panel(page)
    if panel is None:
        logger.warning("Results feed not found; skipping scroll")
        return

    seen_count = 0
    no_change = 0
    while no_change < MAX_SCROLL_NO_CHANGE:
        await panel.evaluate("(el) => el.scrollBy(0, el.clientHeight)")
        await random_delay(1.0, 2.0)
        cards = await panel.locator('a[href*="/maps/place/"]').count()
        end_marker = await page.locator('p:has-text("Vous êtes arrivé")').count()
        if cards == seen_count:
            no_change += 1
        else:
            no_change = 0
            seen_count = cards
        if end_marker:
            logger.info("Hit end-of-list marker after %d results", cards)
            break
    logger.info("Finished scrolling: %d result cards", seen_count)


def _clean_phone(raw: str) -> str:
    if not raw:
        return ""
    match = PHONE_REGEX.search(raw)
    if not match:
        return ""
    digits = re.sub(r"[^\d+]", "", match.group(0))
    return digits


async def _extract_side_panel(page: Page, logger: logging.Logger) -> dict[str, str]:
    """Pull name/phone/address/website from the currently open side panel."""
    data: dict[str, str] = {"name": "", "phone": "", "address": "", "website": ""}
    try:
        await page.wait_for_selector('h1.DUwDvf, h1[class*="fontHeadlineLarge"]', timeout=10_000)
    except PlaywrightTimeout:
        logger.debug("Side panel header did not appear")
        return data

    try:
        name = await page.locator('h1.DUwDvf, h1[class*="fontHeadlineLarge"]').first.inner_text()
        data["name"] = name.strip()
    except Exception:
        pass

    button_selectors = {
        "address": 'button[data-item-id="address"]',
        "phone": 'button[data-item-id^="phone"]',
        "website": 'a[data-item-id="authority"]',
    }
    for key, selector in button_selectors.items():
        try:
            locator = page.locator(selector).first
            if await locator.count() == 0:
                continue
            if key == "website":
                href = await locator.get_attribute("href")
                data["website"] = (href or "").strip()
            else:
                label = await locator.get_attribute("aria-label") or ""
                text = await locator.inner_text()
                value = label or text
                if key == "phone":
                    data["phone"] = _clean_phone(value)
                else:
                    data["address"] = re.sub(r"^Adresse:\s*", "", value).strip()
        except Exception as exc:
            logger.debug("Side panel %s extraction failed: %s", key, exc)
    return data


async def _close_side_panel(page: Page) -> None:
    try:
        await page.keyboard.press("Escape")
    except Exception:
        pass


async def _process_query(
    context: BrowserContext,
    *,
    city: str,
    category_key: str,
    category_query: str,
    seen: set[str],
    logger: logging.Logger,
) -> list[StoreListing]:
    page = await context.new_page()
    page.set_default_timeout(PAGE_TIMEOUT_MS)
    results: list[StoreListing] = []
    query = build_query(category_query, city)
    try:
        await page.goto(GOOGLE_MAPS_URL, wait_until="domcontentloaded")
        await _accept_cookie_consent(page, logger)

        if await _detect_captcha(page):
            logger.warning("CAPTCHA detected; pausing %ds", CAPTCHA_PAUSE_SECONDS)
            await asyncio.sleep(CAPTCHA_PAUSE_SECONDS)
            await page.reload(wait_until="domcontentloaded")
            await _accept_cookie_consent(page, logger)
            if await _detect_captcha(page):
                logger.error("CAPTCHA still present after retry; aborting query %s", query)
                return results

        await _run_search(page, query, logger)

        try:
            await page.wait_for_selector('div[role="feed"], div.section-no-result', timeout=PAGE_TIMEOUT_MS)
        except PlaywrightTimeout:
            logger.warning("No feed loaded for query: %s", query)
            return results

        if await page.locator('div.section-no-result, p:has-text("Aucun résultat")').count():
            logger.info("Zero results for query: %s", query)
            return results

        await _scroll_results(page, logger)

        feed = page.locator('div[role="feed"]').first
        cards = feed.locator('a[href*="/maps/place/"]')
        total = await cards.count()
        logger.info("Processing %d listings for %s / %s", total, city, category_key)

        for idx in range(total):
            card = cards.nth(idx)
            try:
                await card.scroll_into_view_if_needed()
                await card.click()
            except Exception as exc:
                logger.warning("Click failed on card %d: %s", idx, exc)
                continue

            await random_delay(*ACTION_DELAY_RANGE)

            try:
                data = await _extract_side_panel(page, logger)
            except Exception as exc:
                logger.warning("Side panel extraction failed: %s", exc)
                await _close_side_panel(page)
                continue

            if not data.get("name"):
                await _close_side_panel(page)
                continue

            key = dedup_key(data["name"], city)
            if key in seen:
                logger.debug("Dedup skip: %s", data["name"])
                await _close_side_panel(page)
                continue
            seen.add(key)

            listing = StoreListing(
                name=data.get("name", ""),
                phone=data.get("phone", ""),
                address=data.get("address", ""),
                website=data.get("website", ""),
                city=city,
                category=category_key,
                google_maps_url=page.url,
            )
            results.append(listing)
            await _close_side_panel(page)
    finally:
        await page.close()
    return results


async def collect_listings(
    *,
    cities: list[str],
    categories: list[tuple[str, str]],
    headed: bool = False,
    insecure: bool = False,
    logger: logging.Logger,
    on_batch=None,
) -> list[StoreListing]:
    """Run the full search matrix and return collected listings.

    on_batch(listings) is invoked after each query for incremental persistence.
    """
    seen: set[str] = set()
    all_results: list[StoreListing] = []

    launch_args = ["--disable-blink-features=AutomationControlled"]
    if insecure:
        launch_args.append("--ignore-certificate-errors")
        logger.warning("Insecure mode: TLS errors ignored (use only in trusted/sandboxed networks)")

    async with async_playwright() as pw:
        browser = await pw.chromium.launch(
            headless=not headed,
            args=launch_args,
        )
        context = await browser.new_context(
            user_agent=USER_AGENT,
            locale=LOCALE,
            timezone_id=TIMEZONE,
            viewport={"width": 1366, "height": 900},
            ignore_https_errors=insecure,
        )
        await context.add_init_script(
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined});"
        )
        try:
            for city in cities:
                for category_key, category_query in categories:
                    logger.info("=== Query: %s / %s ===", city, category_key)
                    try:
                        batch = await _process_query(
                            context,
                            city=city,
                            category_key=category_key,
                            category_query=category_query,
                            seen=seen,
                            logger=logger,
                        )
                    except Exception as exc:
                        logger.exception("Query crashed (%s / %s): %s", city, category_key, exc)
                        batch = []

                    all_results.extend(batch)
                    if on_batch and batch:
                        try:
                            on_batch(batch)
                        except Exception as exc:
                            logger.warning("on_batch handler failed: %s", exc)

                    await random_delay(*QUERY_DELAY_RANGE)
        finally:
            await context.close()
            await browser.close()
    return all_results
