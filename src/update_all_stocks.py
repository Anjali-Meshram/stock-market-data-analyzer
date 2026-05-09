from ingest import fetch_daily
from indicators import compute_indicators

# List of stock tickers
tickers = [
    "TCS.NS",
    "INFY.NS",
    "RELIANCE.NS",
    "HDFCBANK.NS",
    "ICICIBANK.NS"
]

# Process each stock
for ticker in tickers:

    print(f"\nProcessing {ticker}...")

    # Fetch stock data
    fetch_daily(ticker)

    # Calculate indicators
    compute_indicators(ticker)

    print(f"{ticker} updated successfully!")

print("\nAll stocks updated successfully!")