import sqlite3
import pandas as pd

from ta.trend import SMAIndicator, MACD
from ta.momentum import RSIIndicator


def compute_indicators(ticker):

    # Connect database
    con = sqlite3.connect("db/market.db")

    # Load stock data
    query = """
    SELECT date, close
    FROM candles_daily
    WHERE ticker = ?
    ORDER BY date
    """

    df = pd.read_sql_query(query, con, params=[ticker])

    print(df.head())

    # Close price series
    close_prices = df['close']

    # SMA
    df['sma20'] = SMAIndicator(close_prices, window=20).sma_indicator()
    df['sma50'] = SMAIndicator(close_prices, window=50).sma_indicator()

    # RSI
    df['rsi14'] = RSIIndicator(close_prices, window=14).rsi()

    # MACD
    macd = MACD(close_prices)

    df['macd'] = macd.macd()
    df['macd_signal'] = macd.macd_signal()
    df['macd_hist'] = macd.macd_diff()

    # Remove null values
    df = df.dropna()

    print(df.head())

    # Save indicators into database
    cursor = con.cursor()

    for _, row in df.iterrows():

        cursor.execute("""
            INSERT OR REPLACE INTO indicators_daily
            (
                ticker,
                date,
                sma20,
                sma50,
                rsi14,
                macd,
                macd_signal,
                macd_hist
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            ticker,
            row['date'],
            row['sma20'],
            row['sma50'],
            row['rsi14'],
            row['macd'],
            row['macd_signal'],
            row['macd_hist']
        ))

    con.commit()
    con.close()

    print("Indicators calculated successfully!")


if __name__ == "__main__":

    ticker = input("Enter stock ticker: ")

    compute_indicators(ticker)