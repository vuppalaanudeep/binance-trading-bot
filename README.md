# Binance Futures Testnet Trading Bot

## Setup
pip install -r requirements.txt

Add API keys in .env:
API_KEY=your_key
API_SECRET=your_secret

## Run

Market Order:
py cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.005

Limit Order:
py cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.005 --price 70000

## Features
- Market & Limit orders
- BUY/SELL support
- CLI based
- Logging
- Error handling
