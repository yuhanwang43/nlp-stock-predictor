import pandas as pd
import os
import re
from collections import Counter

# Financial keywords to track — these are the signals that matter
FINANCIAL_KEYWORDS = {
    # Positive signals
    "beat":        "positive",
    "record":      "positive",
    "growth":      "positive",
    "profit":      "positive",
    "dividend":    "positive",
    "upgrade":     "positive",
    "raised":      "positive",
    "guidance":    "positive",
    "innovation":  "positive",

    # Negative signals
    "miss":        "negative",
    "loss":        "negative",
    "layoff":      "negative",
    "lawsuit":     "negative",
    "downgrade":   "negative",
    "cut":         "negative",
    "recall":      "negative",
    "fine":        "negative",
    "investigation": "negative",

    # Macro / topic signals
    "inflation":   "macro",
    "recession":   "macro",
    "interest rate": "macro",
    "fed":         "macro",
    "tariff":      "macro",
    "regulation":  "macro",
    "earnings":    "event",
    "acquisition": "event",
    "merger":      "event",
}


def extract_keywords(text):
    """
    Scans text for financial keywords and returns which ones were found.
    """
    text_lower = text.lower()
    found = {}
    for keyword, category in FINANCIAL_KEYWORDS.items():
        found[keyword] = 1 if keyword in text_lower else 0
    return found


def analyze_keywords_from_news(ticker):
    """
    Reads the news CSV and extracts keyword flags for each headline.
    Saves a CSV where each column is a keyword (1 = mentioned, 0 = not).
    """
    input_path = f"data/news/{ticker}_news.csv"

    if not os.path.exists(input_path):
        print(f"No news file found. Run the news collector first.")
        return None

    df = pd.read_csv(input_path)
    print(f"Extracting keywords from {len(df)} headlines...")

    rows = []
    for _, row in df.iterrows():
        text = str(row["title"]) + " " + str(row.get("description", ""))
        keywords = extract_keywords(text)
        keywords["date"]   = row["date"]
        keywords["ticker"] = ticker
        rows.append(keywords)

    keyword_df = pd.DataFrame(rows)

    # Move date and ticker to the front
    cols = ["date", "ticker"] + [c for c in keyword_df.columns
                                  if c not in ["date", "ticker"]]
    keyword_df = keyword_df[cols]

    os.makedirs("data/nlp", exist_ok=True)
    output_path = f"data/nlp/{ticker}_keywords.csv"
    keyword_df.to_csv(output_path, index=False)

    print(f"Saved to {output_path}")

    # Show which keywords appeared most often
    keyword_cols = [c for c in keyword_df.columns
                    if c not in ["date", "ticker"]]
    totals = keyword_df[keyword_cols].sum().sort_values(ascending=False)
    print("\nTop keywords found:")
    print(totals.head(10))

    return keyword_df


if __name__ == "__main__":
    analyze_keywords_from_news("AAPL")