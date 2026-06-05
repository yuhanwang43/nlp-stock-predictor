import yfinance as yf
import pandas as pd
import os

def collect_prices(ticker, start_date, end_date):
    """
    Downloads historical stock price data for a given ticker.
    Example: collect_prices("AAPL", "2023-01-01", "2024-01-01")
    """
    print(f"Fetching price data for {ticker}...")

    # Download the data from Yahoo Finance (free, no API key needed)
    stock = yf.Ticker(ticker)
    df = stock.history(start=start_date, end=end_date)

    # Keep only the columns we care about
    df = df[["Open", "High", "Low", "Close", "Volume"]]

    # Save to a CSV file in the data folder
    os.makedirs("data/prices", exist_ok=True)
    output_path = f"data/prices/{ticker}_{start_date}_{end_date}.csv"
    df.to_csv(output_path)

    print(f"Saved {len(df)} rows to {output_path}")
    return df


# Test it by running this file directly
if __name__ == "__main__":
    df = collect_prices("AAPL", "2023-01-01", "2024-01-01")
    print(df.head())