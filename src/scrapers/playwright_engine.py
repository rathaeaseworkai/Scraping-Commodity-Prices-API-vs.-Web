from playwright.sync_api import sync_playwright
from src.config import TARGET_URL, COMMODITIES_TO_TRACK

class PlaywrightEngine:
    def __init__(self, headless=True):
        self.headless = headless

    def fetch_prices(self):
        results = {}
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=self.headless)
            page = browser.new_page()
            page.goto(TARGET_URL, wait_until="networkidle")

            for commodity in COMMODITIES_TO_TRACK:
                try:
                    # Finds the row containing the text, then gets the price cell
                    price_text = page.locator(f"tr:has-text('{commodity}')").locator("td").nth(1).inner_text()
                    results[commodity] = float(price_text.replace(",", ""))
                except Exception as e:
                    print(f"Error scraping {commodity}: {e}")
                    results[commodity] = None
            
            browser.close()
        return results