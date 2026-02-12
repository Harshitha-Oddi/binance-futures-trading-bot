# Binance Futures Testnet Trading Bot

## Objective
A simplified trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

## Features
- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- CLI input validation
- Structured code
- Logging to file
- Exception handling

## Setup Instructions

1. Create virtual environment

   python -m venv venv
   source venv/bin/activate   (Linux/Mac)
   venv\Scripts\activate      (Windows)

2. Install dependencies

   pip install -r requirements.txt

3. Create .env file and add:

   BINANCE_API_KEY=your_key
   BINANCE_API_SECRET=your_secret

4. Run Examples

### MARKET Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### LIMIT Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Logs

All logs are stored in:

logs/trading_bot.log
