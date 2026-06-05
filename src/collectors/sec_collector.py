import requests
import pandas as pd
import os

# SEC requires a user-agent header with your contact info (their rule)
HEADERS = {
    "User-Agent": "yuhan yuhanwang43@gmail.com"  # replace with yours
}

def get_company_cik(ticker):
    """
    Looks up the SEC's internal ID (CIK) for a company by ticker symbol.
    """
    url = "https://efts.sec.gov/LATEST/search-index?q=%22{}%22&dateRange=custom&startdt=2020-01-01&enddt=2024-01-01&forms=10-K".format(ticker)
    
    # Use the SEC's ticker-to-CIK mapping file
    mapping_url = "https://www.sec.gov/files/company_tickers.json"
    response = requests.get(mapping_url, headers=HEADERS)
    data = response.json()

    # Search for our ticker in the mapping
    for entry in data.values():
        if entry["ticker"].upper() == ticker.upper():
            cik = str(entry["cik_str"]).zfill(10)  # pad to 10 digits
            print(f"Found CIK for {ticker}: {cik}")
            return cik

    print(f"Could not find CIK for {ticker}")
    return None


def collect_sec_filings(ticker, form_type="10-K", max_filings=5):
    """
    Downloads recent SEC filings (10-K = annual report, 10-Q = quarterly).
    Saves the filing text so we can run NLP on it later.
    """
    cik = get_company_cik(ticker)
    if not cik:
        return None

    # Get list of filings from SEC EDGAR API
    url = f"https://data.sec.gov/submissions/CIK{cik}.json"
    response = requests.get(url, headers=HEADERS)
    data = response.json()

    filings = data["filings"]["recent"]
    forms = filings["form"]
    dates = filings["filingDate"]
    accession_numbers = filings["accessionNumber"]

    # Filter to just the form type we want (e.g. 10-K)
    results = []
    for i, form in enumerate(forms):
        if form == form_type and len(results) < max_filings:
            results.append({
                "ticker": ticker,
                "form": form,
                "date": dates[i],
                "accession": accession_numbers[i]
            })

    df = pd.DataFrame(results)

    # Save the index of filings found
    os.makedirs("data/filings", exist_ok=True)
    output_path = f"data/filings/{ticker}_{form_type}_index.csv"
    df.to_csv(output_path, index=False)

    print(f"Found {len(df)} {form_type} filings for {ticker}")
    print(df)
    return df


if __name__ == "__main__":
    collect_sec_filings("AAPL", form_type="10-K")