from price_collector import collect_prices
from news_collector import collect_news
from sec_collector import collect_sec_filings

TICKER     = "AAPL"
START_DATE = "2023-01-01"
END_DATE   = "2024-01-01"

if __name__ == "__main__":
    print("=" * 40)
    print(f"Running data pipeline for {TICKER}")
    print("=" * 40)

    print("\n[1/3] Collecting stock prices...")
    collect_prices(TICKER, START_DATE, END_DATE)

    print("\n[2/3] Collecting news headlines...")
    collect_news(TICKER)

    print("\n[3/3] Collecting SEC filings...")
    collect_sec_filings(TICKER, form_type="10-K")

    print("\nDone! Check your data/ folder.")