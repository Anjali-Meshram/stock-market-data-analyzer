import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np


st.set_page_config(
    page_title="Stock Market Analyzer",
    layout="wide"
)

st.title("📈 Stock Market Data Analyzer")


# Sidebar
ticker = st.selectbox(
    "Enter Stock Ticker",
    [
          "TCS.NS",
          "INFY.NS", 
          "RELIANCE.NS", 
          "HDFCBANK.NS",
          "ICICIBANK.NS"
    ]
)


# Load Data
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


df = load_data(ticker)


# KPI Metrics
latest_close = round(df['close'].iloc[-1], 2)

highest_price = round(df['close'].max(), 2)

lowest_price = round(df['close'].min(), 2)

volatility = round(
    df['close'].pct_change().std() * np.sqrt(252) * 100,
    2
)


col1, col2, col3, col4 = st.columns(4)

col1.metric("Latest Price", latest_close)

col2.metric("Highest Price", highest_price)

col3.metric("Lowest Price", lowest_price)

col4.metric("Volatility %", volatility)


# Price Chart
st.subheader("📊 Price with SMA")

fig = go.Figure()

fig.add_trace(
    go.Scatter(
        x=df['date'],
        y=df['close'],
        name='Close Price'
    )
)

fig.add_trace(
    go.Scatter(
        x=df['date'],
        y=df['sma20'],
        name='SMA20'
    )
)

fig.add_trace(
    go.Scatter(
        x=df['date'],
        y=df['sma50'],
        name='SMA50'
    )
)

st.plotly_chart(fig, use_container_width=True)


# RSI Chart
st.subheader("📉 RSI Indicator")

rsi_fig = px.line(
    df,
    x='date',
    y='rsi14',
    title='RSI14'
)

st.plotly_chart(rsi_fig, use_container_width=True)


# MACD Chart
st.subheader("📈 MACD Indicator")

macd_fig = go.Figure()

macd_fig.add_trace(
    go.Scatter(
        x=df['date'],
        y=df['macd'],
        name='MACD'
    )
)

macd_fig.add_trace(
    go.Scatter(
        x=df['date'],
        y=df['macd_signal'],
        name='Signal'
    )
)

st.plotly_chart(macd_fig, use_container_width=True)


# Data Preview
st.subheader("📄 Stock Data")

st.dataframe(df.tail(20))