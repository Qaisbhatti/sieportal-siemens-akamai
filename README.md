# SiePortal (Siemens)

Siemens product portal behind Akamai.

## What this is

Python scraper that collects structured data from **SiePortal (Siemens)**. Pages are fetched, parsed, and written to a JSON/CSV dataset.

## Script

- `prouct_page.py` — entry point.

Run:

```bash
python prouct_page.py
```

You may need to `pip install` the libraries the script imports (requests / httpx / playwright / selenium / pandas / beautifulsoup4 — see the top of the script).

## Data

- `test_json.json` — scraped output (~0.0 MB).

## Status

Personal scraping project. Code is provided as-is.

## Notes

- This project was written for educational purposes.
- Respect the target site's `robots.txt` and terms of service before re-running.
