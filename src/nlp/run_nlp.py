from sentiment_extractor import analyze_news_file
from keyword_extractor import analyze_keywords_from_news
import pandas as pd
import os

def run_nlp_pipeline(ticker):
    print("=" * 40)
    print(f"Running NLP pipeline for {ticker}")
    print("=" * 40)

    print("\n[1/2] Running sentiment analysis...")
    sentiment_df = analyze_news_file(ticker)

    print("\n[2/2] Extracting keywords...")
    keyword_df = analyze_keywords_from_news(ticker)

    if sentiment_df is None or keyword_df is None:
        print("Could not complete pipeline — check that news data exists.")
        return

    # Merge the two outputs on date
    print("\nMerging sentiment and keywords...")
    merged = pd.merge(sentiment_df, keyword_df, on="date", how="inner")

    output_path = f"data/nlp/{ticker}_nlp_features.csv"
    merged.to_csv(output_path, index=False)

    print(f"\nFinal NLP features saved to {output_path}")
    print(f"Shape: {merged.shape[0]} rows x {merged.shape[1]} columns")
    print("\nFirst row preview:")
    print(merged.iloc[0])


if __name__ == "__main__":
    run_nlp_pipeline("AAPL")