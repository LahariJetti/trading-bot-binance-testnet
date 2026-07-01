# Binance Futures Testnet Trading Bot

## Description
A Python CLI application to place BUY and SELL Market and Limit orders on the Binance Futures Testnet.

## Features
- Market Orders
- Limit Orders
- BUY and SELL
- Input validation
- Logging
- Exception handling

## Installation

```bash
pip install -r requirements.txt
```

## Configure

Create a `.env` file:

API_KEY=your_api_key
API_SECRET=your_api_secret

## Run

Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 90000
```

## Assumptions

- Uses Binance Futures Testnet.
- API credentials are stored in `.env`.