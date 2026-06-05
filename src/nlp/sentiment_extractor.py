from transformers import pipeline
import pandas as pd
import os

def load_finbert():
    """
    Loads FinBERT using the pipeline API.
    First run downloads the model (~500MB), then it's cached.
    """
    print("Loading FinBERT model...")
    pipe = pipeline(
        "text-classification",
        model="ProsusAI/finbert",
        return_all_scores=True
    )
    print("Model loaded.")
    return pipe


def get_sentiment(text, pipe):
    """
    Runs one piece of text through FinBERT.
    Returns sentiment scores for negative, neutral, positive.
    """
    # Truncate to avoid token limit
    text = str(text)[:512]

    results = pipe(text)[0]
    scores = {r["label"]: round(r["score"], 4) for r in results}

    return {
        "negative": scores.get("negative", 0),
        "neutral":  scores.get("neutral",  0),
        "positive": scores.get("positive", 0),
        "label":    max(scores, key=scores.get)
    }


def analyze_news_file(ticker):
    """
    Reads the news CSV, runs each headline through FinBERT,
    and saves results with sentiment scores attached.
    """
    input_path = f"data/news/{ticker}_news.csv"

    if not os.path.exists(input_path):
        print(f"No news file found at {input_path}")
        print("Run the news collector first.")
        return None

    df = pd.read_csv(input_path)
    print(f"Analyzing {len(df)} headlines for {ticker}...")

    pipe = load_finbert()

    results = []
    for i, row in df.iterrows():
        text = str(row["title"]) + ". " + str(row.get("description", ""))
        sentiment = get_sentiment(text, pipe)

        results.append({
            "date":     row["date"],
            "source":   row["source"],
            "title":    row["title"],
            "negative": sentiment["negative"],
            "neutral":  sentiment["neutral"],
            "positive": sentiment["positive"],
            "label":    sentiment["label"]
        })

        if (i + 1) % 10 == 0:
            print(f"  Processed {i + 1}/{len(df)} headlines...")

    output_df = pd.DataFrame(results)

    os.makedirs("data/nlp", exist_ok=True)
    output_path = f"data/nlp/{ticker}_sentiment.csv"
    output_df.to_csv(output_path, index=False)

    print(f"\nDone! Saved to {output_path}")
    print(output_df["label"].value_counts())
    return output_df


if __name__ == "__main__":
    df = analyze_news_file("AAPL")
    if df is not None:
        print("\nSample output:")
        print(df[["date", "title", "label", "positive", "negative"]].head())