from scrapers.playwright_engine import PlaywrightEngine
from utils.formatter import format_row
from utils.database import save_to_csv

def main():
    print("🚀 Starting Daily Commodity Scrape...")
    
    engine = PlaywrightEngine(headless=True)
    raw_data = engine.fetch_prices()
    
    for name, price in raw_data.items():
        if price:
            clean_data = format_row({"name": name, "price": price})
            save_to_csv(clean_data)
            print(f"✅ Saved {name}: ${price}")
        else:
            print(f"❌ Failed to retrieve {name}")

if __name__ == "__main__":
    main()