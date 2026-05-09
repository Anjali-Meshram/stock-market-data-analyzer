from fastapi import FastAPI
import sqlite3
import pandas as pd
import numpy as np

app = FastAPI()


# Home route
@app.get("/")
def home():

    return {
        "message": "Stock Market Analyzer API Running"
    }


# Chart API
@app.get("/chart/{ticker}")
def get_chart(ticker: str):

    con = sqlite3.connect("db/market.db")

    query = """
    SELECT
        c.date,
        c.close,
        i.sma20,
        i.sma50
    FROM candles_daily c
    JOIN indicators_daily i
    ON c.ticker = i.ticker
    AND c.date = i.date
    WHERE c.ticker = ?
    ORDER BY c.date
    """

    df = pd.read_sql_query(query, con, params=[ticker])

    con.close()

    return df.tail(100).to_dict(orient="records")


# Backtest API
@app.get("/backtest/{ticker}")
def backtest(ticker: str):

    con = sqlite3.connect("db/market.db")

    query = """
    SELECT
        c.date,
        c.close,
        i.sma20,
        i.sma50
    FROM candles_daily c
    JOIN indicators_daily i
    ON c.ticker = i.ticker
    AND c.date = i.date
    WHERE c.ticker = ?
    ORDER BY c.date
    """

    df = pd.read_sql_query(query, con, params=[ticker])

    con.close()

    # Strategy
    df['signal'] = np.where(df['sma20'] > df['sma50'], 1, 0)

    df['position'] = df['signal'].shift(1)

    df['market_return'] = df['close'].pct_change()

    df['strategy_return'] = (
        df['position'] * df['market_return']
    )

    df['equity_curve'] = (
        1 + df['strategy_return']
    ).cumprod()

    total_return = (
        df['equity_curve'].iloc[-1] - 1
    ) * 100

    sharpe_ratio = (
        np.sqrt(252) *
        df['strategy_return'].mean() /
        df['strategy_return'].std()
    )

    return {
        "ticker": ticker,
        "Total Return (%)": round(total_return, 2),
        "Sharpe Ratio": round(sharpe_ratio, 2)
    }