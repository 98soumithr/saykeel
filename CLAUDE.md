# CLAUDE.md — France Google Maps Store Scraper

## Project Overview
Python CLI tool that scrapes physical retail stores (clothing, brand clothing, sunglasses) from Google Maps across 4 French cities: Monaco, Paris, Nice, Cannes. Extracts store name, phone, email, address, website. Exports to CSV.

## Tech Stack
- Python 3.11+
- Playwright (chromium, stealth mode)
- BeautifulSoup4 (website email extraction)
- csv module (export)
- asyncio (async scraping)

## Project Structure
france-scraper/
├── CLAUDE.md
├── requirements.txt
├── main.py              # Entry point — CLI runner
├── scraper/
│   ├── __init__.py
│   ├── maps_scraper.py  # Google Maps scraping logic
│   ├── email_scraper.py # Website crawling for emails
│   ├── config.py        # Search queries, cities, categories
│   └── utils.py         # Helpers: dedup, delay, retry, CSV export
├── output/
│   └── (CSV files land here)
└── logs/
    └── (log files land here)

## Architecture Decisions
- Playwright over Selenium: better async support, built-in stealth
- Modular scrapers: maps_scraper and email_scraper are independent
- Two-pass approach: first collect all store listings from Maps, then batch-crawl websites for emails
- Random delays 2-5s between actions to avoid detection
- French locale (Google.fr, accept French cookie consent)

## Search Matrix (12 queries)
Cities: Monaco, Paris, Nice, Cannes
Categories: magasin de vêtements, boutique de marque vêtements, magasin de lunettes de soleil
Use FRENCH search terms on Google Maps for better local results.

## Critical Implementation Details
1. Google Maps cookie consent popup MUST be handled first (French GDPR)
2. Scroll the left results panel until no new results load (not the map)
3. Each listing must be clicked to get phone number (not visible in list view)
4. Phone numbers are in the side panel under the listing details
5. Website URLs are in the side panel — collect for email pass
6. Use regex + BeautifulSoup for email extraction on store websites
7. Check /contact, /about, /mentions-legales pages for emails (French sites)
8. Deduplicate by normalized store name + city combo
9. Rate limit: 2-5 second random delay between clicks, 5-10s between queries
10. If a query returns 0 results, log it and continue — don't crash

## Email Extraction Strategy
- Primary: regex r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}' on page source
- Check these paths on each website: /, /contact, /about, /mentions-legales, /nous-contacter
- Filter out generic emails: noreply@, no-reply@, support@, info@ (keep but mark as generic)
- Timeout per website: 10 seconds max
- If site unreachable, log and move on

## CSV Output Format
name, phone, email, email_type, address, website, city, category, google_maps_url, scraped_at

email_type values: direct, generic, not_found

## Error Handling
- Wrap every network call in try/except
- Log all errors to logs/scraper.log with timestamps
- If a single listing fails, skip and continue
- If Google blocks (CAPTCHA), pause 60 seconds and retry once
- Save partial results every 20 listings (don't lose progress on crash)

## Commands
pip install -r requirements.txt
playwright install chromium
python main.py                    # Run full scrape
python main.py --city paris       # Single city
python main.py --category clothes # Single category
python main.py --headed           # Watch browser (debug mode)
python main.py --skip-emails      # Maps only, no website crawl

## Testing
- Test cookie consent handling first (run --headed on google.fr/maps)
- Test with 1 city + 1 category before full run
- Verify CSV output has no empty name fields
- Check that phone numbers include country code (+33 or +377 for Monaco)
