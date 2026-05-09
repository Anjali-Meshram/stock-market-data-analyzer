import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

# Create output folder
os.makedirs("outputs", exist_ok=True)


def load_data(ticker):

    con = sqlite3.connect("db/market.db")

    query = """
    SELECT
        c.date,
        c.close,
        i.sma20,
        i.sma50,
        i.rsi14,
        i.macd,
        i.macd_signal
    FROM candles_daily c
    JOIN indicators_daily i
    ON c.ticker = i.ticker
    AND c.date = i.date
    WHERE c.ticker = ?
    ORDER BY c.date
    """

    df = pd.read_sql_query(query, con, params=[ticker])

    con.close()

    return df


def plot_price_and_sma(df, ticker):

    plt.figure(figsize=(12, 6))

    plt.plot(df['close'], label='Close Price')
    plt.plot(df['sma20'], label='SMA20')
    plt.plot(df['sma50'], label='SMA50')

    plt.title(f"{ticker} Price with SMA")
    plt.xlabel("Days")
    plt.ylabel("Price")

    plt.legend()

    plt.savefig(f"outputs/{ticker}_sma_chart.png")

    plt.close()

    print("SMA chart saved!")


def plot_rsi(df, ticker):

    plt.figure(figsize=(12, 4))

    plt.plot(df['rsi14'], label='RSI14')

    plt.axhline(70, linestyle='--')
    plt.axhline(30, linestyle='--')

    plt.title(f"{ticker} RSI")
    plt.legend()

    plt.savefig(f"outputs/{ticker}_rsi_chart.png")

    plt.close()

    print("RSI chart saved!")


def plot_macd(df, ticker):

    plt.figure(figsize=(12, 5))

    plt.plot(df['macd'], label='MACD')
    plt.plot(df['macd_signal'], label='Signal')

    plt.title(f"{ticker} MACD")
    plt.legend()

    plt.savefig(f"outputs/{ticker}_macd_chart.png")

    plt.close()

    print("MACD chart saved!")


if __name__ == "__main__":

    ticker = input("Enter stock ticker: ")

    data = load_data(ticker)

    print(data.head())

    plot_price_and_sma(data, ticker)

    plot_rsi(data, ticker)

    plot_macd(data, ticker)

    print("All charts generated successfully!")