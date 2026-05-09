# 📈 Stock Market Data Analyzer

## 📌 Project Overview

Stock Market Data Analyzer is a Python-based financial analytics platform that fetches stock market data, stores it in a database, computes technical indicators, performs backtesting, and visualizes insights using an interactive dashboard.

This project is designed for:
- Python Development
- Data Analytics
- Financial Analysis
- FinTech Learning
- Backend API Development



# 🚀 Features

✅ Stock market data fetching using Yahoo Finance  
✅ SQLite database integration  
✅ Technical indicators calculation  
✅ SMA20 and SMA50 analysis  
✅ RSI analysis  
✅ MACD analysis  
✅ Volatility calculation  
✅ Backtesting engine  
✅ Streamlit dashboard  
✅ FastAPI backend APIs  
✅ Multi-stock batch processing  
✅ Data visualization and charting  



# 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- SQLite
- yFinance
- Matplotlib
- Plotly
- Streamlit
- FastAPI
- Uvicorn
- TA Library



# 📂 Folder Structure

```bash
Stock-Market-Analyzer/
│
├── api/
├── db/
├── outputs/
├── reports/
├── src/
├── dashboard.py
├── requirements.txt
├── README.md
└── .gitignore




# 📊 Workflow

1. Fetch stock data using yFinance
2. Store stock data in SQLite database
3. Calculate technical indicators
4. Perform backtesting
5. Generate insights and charts
6. Visualize data using Streamlit dashboard
7. Serve APIs using FastAPI



# 📈 Technical Indicators Used

## SMA (Simple Moving Average)

- SMA20
- SMA50
Used for trend analysis and crossover strategy.


## RSI (Relative Strength Index)
Measures overbought and oversold conditions.

## MACD (Moving Average Convergence Divergence)
Measures trend momentum.


# 🔥 Backtesting Strategy

Implemented SMA crossover strategy:
- BUY when SMA20 > SMA50
- SELL when SMA20 < SMA50

Performance Metrics:
- Total Return
- Sharpe Ratio
- Maximum Drawdown



# ▶️ How to Run

## 1️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

## 2️⃣ Initialize database
```bash
python src/init_db.py
```

## 3️⃣ Update all stocks
```bash
python src/update_all_stocks.py
```

## 4️⃣ Run dashboard
```bash
streamlit run dashboard.py
```



## 5️⃣ Run FastAPI server
```bash
uvicorn api.app:app --reload
```

Open:
http://127.0.0.1:8000/docs


# 📈 Stocks Analyzed

- TCS.NS
- INFY.NS
- RELIANCE.NS
- HDFCBANK.NS
- ICICIBANK.NS



# 📸 Screenshots to Add

- Project folder structure
- Dashboard UI
- Stock charts
- SMA crossover charts
- Backtesting results
- FastAPI docs
- Terminal outputs



# 🧠 Learning Outcomes

Through this project I learned:

- Financial data analysis
- Time-series analysis
- Technical indicators
- API development
- SQLite database operations
- Data visualization
- Backtesting strategies
- Dashboard development
- Automation pipelines



# ⚠️ Disclaimer

This project is developed for educational and analytical purposes only.

It should not be considered financial advice or investment recommendation.



# 👩‍💻 Author

Anjali Meshram
