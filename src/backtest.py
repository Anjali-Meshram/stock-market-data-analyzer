import sqlite3
import pandas as pd
import numpy as np


def load_data(ticker):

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

    return df


def run_backtest(df):

    # Create signal
    df['signal'] = np.where(df['sma20'] > df['sma50'], 1, 0)

    # Position
    df['position'] = df['signal'].shift(1)

    # Daily returns
    df['market_return'] = df['close'].pct_change()

    # Strategy returns
    df['strategy_return'] = (
        df['position'] * df['market_return']
    )

    # Equity curve
    df['equity_curve'] = (
        1 + df['strategy_return']
    ).cumprod()

    return df


def calculate_metrics(df):

    total_return = (
        df['equity_curve'].iloc[-1] - 1
    ) * 100

    sharpe_ratio = (
        np.sqrt(252) *
        df['strategy_return'].mean() /
        df['strategy_return'].std()
    )

    max_drawdown = (
        (
            df['equity_curve'] /
            df['equity_curve'].cummax()
        ) - 1
    ).min() * 100

    return {
        "Total Return (%)": round(total_return, 2),
        "Sharpe Ratio": round(sharpe_ratio, 2),
        "Max Drawdown (%)": round(max_drawdown, 2)
    }


if __name__ == "__main__":

    ticker = input("Enter stock ticker: ")

    data = load_data(ticker)

    results = run_backtest(data)

    metrics = calculate_metrics(results)

    print("\nBACKTEST RESULTS")
    print("-------------------")

    for key, value in metrics.items():
        print(f"{key}: {value}")