# 🤖 AI Trading Bot — Sentiment-Based Algorithmic Trader

A Python-based algorithmic trading bot that uses **NLP sentiment analysis** on financial news to make automated buy/sell decisions. Built with Lumibot, Alpaca Markets API, and FinBERT — a financial sentiment AI model.

---

## 🧠 How It Works

The bot reads real-time financial news headlines for a given stock symbol, analyzes the sentiment using **FinBERT** (a BERT model fine-tuned on financial data), and places bracket orders automatically based on the sentiment probability.

```
Fetch News Headlines (Alpaca API)
        ↓
Analyze Sentiment (FinBERT NLP Model)
        ↓
Positive (>99.9%) → BUY with take profit +20%, stop loss -5%
Negative (>99.9%) → SELL with take profit -20%, stop loss +5%
        ↓
Execute Bracket Order (Alpaca Paper Trading)
```

---

## ⚙️ Features

- 📰 **News-driven trading** — fetches last 3 days of headlines for any stock
- 🧠 **FinBERT sentiment analysis** — AI model specifically trained on financial news
- 📊 **Position sizing** — dynamically calculates quantity based on available cash and risk tolerance
- 🔁 **Backtesting support** — test strategy on historical data (2020–2023) using Yahoo Finance
- 🛡️ **Bracket orders** — automatic take profit and stop loss on every trade
- 📄 **Paper trading ready** — runs on Alpaca's paper trading environment (no real money)

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core language |
| Lumibot | Trading strategy framework |
| Alpaca Markets API | Brokerage & news API |
| FinBERT | Financial NLP sentiment model |
| Yahoo Finance | Historical data for backtesting |
| Timedelta | Date range calculations |

---

## 📁 Project Structure

```
ai-trading-bot/
│
├── mltrader.py          # Main trading strategy (MLTrader class)
├── finbert_utils.py     # Sentiment estimation using FinBERT
├── requirements.txt     # Dependencies
└── README.md            # You are here
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/ai-trading-bot.git
cd ai-trading-bot
```

### 2. Install dependencies
```bash
pip install lumibot alpaca-trade-api timedelta transformers torch
```

### 3. Add your Alpaca credentials
```python
API_KEY = "your_api_key"
API_SECRET = "your_api_secret"
BASE_URL = "https://paper-api.alpaca.markets"
```

> Get free API keys at [alpaca.markets](https://alpaca.markets) — paper trading is completely free.

### 4. Run backtesting
```bash
python mltrader.py
```

---

## 📈 Backtesting Configuration

```python
start_date = datetime(2020, 1, 1)
end_date   = datetime(2023, 12, 31)
symbol     = "SPY"          # Stock to trade
cash_at_risk = 0.5          # 50% of cash risked per trade
```

---

## 📊 Trading Logic

```python
# BUY condition
if sentiment == "positive" and probability > 0.999:
    take_profit = last_price * 1.20   # +20% target
    stop_loss   = last_price * 0.95   # -5% protection

# SELL condition
if sentiment == "negative" and probability > 0.999:
    take_profit = last_price * 0.80   # -20% target
    stop_loss   = last_price * 1.05   # +5% protection
```

---

## ⚠️ Disclaimer

This project is built for **educational purposes only.**
This is not financial advice. Do not use this bot with real money without proper testing and understanding of the risks involved.

---

## 👨‍💻 Author

**Bishal** — 1st Year ECE Student, Assam Engineering College  
Building real projects to learn real skills.  

[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?style=flat&logo=github)](https://github.com/yourusername)

---

## 📌 What I Learned Building This

- Working with REST APIs and authentication
- Object Oriented Programming with Python classes
- Using pre-trained NLP models (FinBERT) for real applications
- Backtesting algorithmic trading strategies
- Error handling and position sizing logic
- Reading and understanding financial data
