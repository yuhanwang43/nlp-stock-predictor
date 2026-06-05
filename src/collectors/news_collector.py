import requests
import pandas as pd
import os
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

def collect_news(ticker):
    """
    Fetches recent news headlines for a stock ticker.
    API key is loaded safely from the .env file.
    """
    print(f"Fetching news for {ticker}...")

    # Read the key from the environment — never hardcoded
    api_key = os.getenv("NEWS_API_KEY")

    if not api_key:
        print("Error: NEWS_API_KEY not found in .env file")
        return None

    url = "https://newsapi.org/v2/everything"
    params = {
        "q": ticker,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 100,
        "apiKey": api_key
    }

    response = requests.get(url, params=params)
    data = response.json()

    if data["status"] != "ok":
        print(f"Error: {data.get('message')}")
        return None

    articles = []
    for article in data["articles"]:
        articles.append({
            "date": article["publishedAt"][:10],
            "title": article["title"],
            "description": article["description"],
            "source": article["source"]["name"],
            "url": article["url"]
        })

    df = pd.DataFrame(articles)

    os.makedirs("data/news", exist_ok=True)
    output_path = f"data/news/{ticker}_news.csv"
    df.to_csv(output_path, index=False)

    print(f"Saved {len(df)} articles to {output_path}")
    return df


if __name__ == "__main__":
    df = collect_news("Apple")
    if df is not None:
        print(df.head())