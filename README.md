# 📈 Daily Commodity Price Scraper

A modular Python-based scraper designed to track the daily prices of **Copper**, **Steel**, and **Cotton**. This tool uses Playwright for browser automation to ensure compatibility with dynamic financial websites.

---

## 🛠 Features
- **Modular Architecture:** Separate logic for scraping, formatting, and data storage.
- **Headless Automation:** Uses Playwright (Chromium) to handle JavaScript-heavy sites.
- **Persistent Storage:** Appends daily prices to a CSV for historical analysis.
- **Configurable:** Easily add new commodities via `src/config.py`.

---

## 📂 Project Structure
```text
commodity-scraper/
├── data/               # CSV storage for scraped prices
├── src/
│   ├── scrapers/      # Playwright engine and scraping logic
│   ├── utils/         # Database and formatting helpers
│   ├── config.py      # Target URLs and CSS selectors
│   └── main.py        # Entry point for the scraper
└── requirements.txt    # Python dependencies