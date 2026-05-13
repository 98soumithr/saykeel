"""Search matrix, cities, categories, and tunable scraper constants."""
from __future__ import annotations

from dataclasses import dataclass


CITIES: list[str] = ["Monaco", "Paris", "Nice", "Cannes"]


@dataclass(frozen=True)
class Category:
    key: str
    query: str


CATEGORIES: list[Category] = [
    Category("clothes", "magasin de vêtements"),
    Category("brand_clothes", "boutique de marque vêtements"),
    Category("sunglasses", "magasin de lunettes de soleil"),
]


def build_query(category_query: str, city: str) -> str:
    return f"{category_query} {city}"


GOOGLE_MAPS_URL = "https://www.google.fr/maps"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/124.0.0.0 Safari/537.36"
)
LOCALE = "fr-FR"
TIMEZONE = "Europe/Paris"

ACTION_DELAY_RANGE = (2.0, 5.0)
QUERY_DELAY_RANGE = (5.0, 10.0)
CAPTCHA_PAUSE_SECONDS = 60
PARTIAL_SAVE_EVERY = 20

PAGE_TIMEOUT_MS = 30_000
WEBSITE_TIMEOUT_SECONDS = 10
MAX_SCROLL_NO_CHANGE = 5

EMAIL_PATHS: list[str] = ["/", "/contact", "/about", "/mentions-legales", "/nous-contacter"]
GENERIC_EMAIL_PREFIXES: tuple[str, ...] = ("noreply@", "no-reply@", "support@", "info@", "contact@")

OUTPUT_DIR = "output"
LOG_DIR = "logs"
LOG_FILE = "scraper.log"
CSV_FIELDS: list[str] = [
    "name",
    "phone",
    "email",
    "email_type",
    "address",
    "website",
    "city",
    "category",
    "google_maps_url",
    "scraped_at",
]
