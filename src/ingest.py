import yfinance as yf
import pandas as pd
import sqlite3


def fetch_daily(ticker):

    print(f"Fetching data for {ticker}...")

    # Download stock data
    df = yf.download(
        ticker,
        start="2018-01-01"
    )

    # Handle multi-index columns
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    # Convert column names to lowercase
    df.columns = [col.lower() for col in df.columns]

    # Reset index
    df.reset_index(inplace=True)

    # Ensure first column is date
    if 'date' not in df.columns:
        df.rename(columns={df.columns[0]: 'date'}, inplace=True)

    # Convert date format
    df['date'] = pd.to_datetime(df['date']).dt.date

    # Handle adjusted close column
    if 'adj close' not in df.columns:
        df['adj close'] = df['close']

    # Create database connection
    con = sqlite3.connect("db/market.db")

    # Select required columns
    df_to_save = df[
        [
            'date',
            'open',
            'high',
            'low',
            'close',
            'adj close',
            'volume'
        ]
    ].copy()

    # Add ticker column
    df_to_save['ticker'] = ticker

    # Rename adj close
    df_to_save.rename(
        columns={
            'adj close': 'adj_close'
        },
        inplace=True
    )

    # Reorder columns
    df_to_save = df_to_save[
        [
            'ticker',
            'date',
            'open',
            'high',
            'low',
            'close',
            'adj_close',
            'volume'
        ]
    ]

    # Save into database
    cursor = con.cursor()
    for _, row in df_to_save.iterrows():
        cursor.execute("""
        INSERT OR REPLACE INTO candles_daily
        (ticker, date, open, high, low, close, adj_close, volume)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        row['ticker'],
        str(row['date']),
        float(row['open']),
        float(row['high']),
        float(row['low']),
        float(row['close']),
        float(row['adj_close']),
        int(row['volume'])
    ))
    
    

    con.commit()

    con.close()

    print("Data saved to database successfully")


if __name__ == "__main__":

    ticker = input("Enter stock ticker: ")

    fetch_daily(ticker)