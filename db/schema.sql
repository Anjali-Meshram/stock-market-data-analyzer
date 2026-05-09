CREATE TABLE IF NOT EXISTS candles_daily(
    ticker TEXT,
    date TEXT,
    open REAL,
    high REAL,
    low REAL,
    close REAL,
    adj_close REAL,
    volume INTEGER,
    PRIMARY KEY (ticker, date)
);

CREATE TABLE IF NOT EXISTS indicators_daily(
    ticker TEXT,
    date TEXT,
    sma20 REAL,
    sma50 REAL,
    rsi14 REAL,
    macd REAL,
    macd_signal REAL,
    macd_hist REAL,
    PRIMARY KEY (ticker, date)
);

CREATE TABLE IF NOT EXISTS backtests(
    id TEXT PRIMARY KEY,
    ticker TEXT,
    pnl REAL,
    sharpe REAL,
    trades INTEGER
);