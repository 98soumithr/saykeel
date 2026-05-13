"""Helpers: logging, async delay, retry, dedup, CSV export, normalization."""
from __future__ import annotations

import asyncio
import csv
import logging
import os
import random
import re
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Awaitable, Callable, Iterable, TypeVar

from .config import CSV_FIELDS, LOG_DIR, LOG_FILE, OUTPUT_DIR


T = TypeVar("T")


def ensure_dirs() -> None:
    Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
    Path(LOG_DIR).mkdir(parents=True, exist_ok=True)


def setup_logging(level: int = logging.INFO) -> logging.Logger:
    ensure_dirs()
    logger = logging.getLogger("scraper")
    if logger.handlers:
        return logger
    logger.setLevel(level)
    fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")

    file_handler = logging.FileHandler(os.path.join(LOG_DIR, LOG_FILE), encoding="utf-8")
    file_handler.setFormatter(fmt)
    logger.addHandler(file_handler)

    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(fmt)
    logger.addHandler(stream_handler)
    return logger


async def random_delay(low: float, high: float) -> None:
    await asyncio.sleep(random.uniform(low, high))


async def retry_async(
    fn: Callable[[], Awaitable[T]],
    *,
    attempts: int = 3,
    base_delay: float = 1.0,
    logger: logging.Logger | None = None,
    label: str = "operation",
) -> T | None:
    last_error: BaseException | None = None
    for attempt in range(1, attempts + 1):
        try:
            return await fn()
        except Exception as exc:
            last_error = exc
            if logger:
                logger.warning("%s failed (attempt %d/%d): %s", label, attempt, attempts, exc)
            if attempt < attempts:
                await asyncio.sleep(base_delay * (2 ** (attempt - 1)))
    if logger and last_error is not None:
        logger.error("%s gave up after %d attempts: %s", label, attempts, last_error)
    return None


def normalize_name(name: str) -> str:
    name = unicodedata.normalize("NFKD", name)
    name = "".join(c for c in name if not unicodedata.combining(c))
    name = re.sub(r"[^a-zA-Z0-9]+", " ", name).strip().lower()
    return name


def dedup_key(name: str, city: str) -> str:
    return f"{normalize_name(name)}|{normalize_name(city)}"


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def csv_path(prefix: str = "stores") -> str:
    ensure_dirs()
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    return os.path.join(OUTPUT_DIR, f"{prefix}_{ts}.csv")


def write_csv(path: str, rows: Iterable[dict]) -> None:
    ensure_dirs()
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def append_csv(path: str, rows: Iterable[dict]) -> None:
    ensure_dirs()
    file_exists = Path(path).exists()
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS, extrasaction="ignore")
        if not file_exists:
            writer.writeheader()
        for row in rows:
            writer.writerow(row)
