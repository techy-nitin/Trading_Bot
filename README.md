# Binance Futures Testnet Trading Bot

A Python command-line tool for placing MARKET and LIMIT orders on the **Binance USDT-M Futures Testnet**. It separates CLI parsing, configuration, validation, exchange access, order handling, exceptions and logging into small modules.

> The configured endpoint is the Futures **testnet**. Do not change it to a live trading endpoint without a separate security and risk review.

## Features in the code

- Place MARKET and LIMIT futures orders
- BUY and SELL sides
- Required-field and basic symbol/side/type/quantity/price validation
- Binance API and network error handling through custom exceptions
- Console summaries of requests and order responses
- Rotating logs in `logs/trading.log`
- Helper methods for current/mark prices, exchange information, server time, account balance, open orders, positions, order lookup and cancellation
- Small connection-check scripts for API diagnostics

The main CLI entry point currently places an order. The additional market-data and account/order-management methods are Python helpers, not separate CLI subcommands.

## Requirements

- Python 3.10+
- Binance Futures Testnet API credentials
- Network access to Binance Futures Testnet

## Setup

```bash
git clone https://github.com/techy-nitin/Trading_Bot.git
cd Trading_Bot
python -m venv .venv
```

Activate the virtual environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Install dependencies and configure credentials:

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env`, then fill in the **testnet** key and secret:

```env
BINANCE_API_KEY=YOUR_BINANCE_TESTNET_API_KEY
BINANCE_SECRET_KEY=YOUR_BINANCE_TESTNET_API_SECRET
```

Never commit `.env` or real API credentials.

## Usage

### MARKET order

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

```bash
python main.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

### LIMIT order

A limit order requires `--price`:

```bash
python main.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 90000
```

```bash
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 130000
```

The examples are illustrative only; confirm symbol rules, quantity precision, price filters and testnet balances before submitting orders.

## Useful files

```text
bot/
├── cli.py              # Command-line arguments
├── client.py           # Shared Binance testnet client
├── config.py           # Environment/configuration
├── market_data.py      # Prices, exchange info and market data
├── orders.py           # Order placement and account/order helpers
├── validators.py       # Basic input validation
├── exceptions.py       # Domain-specific errors
└── logging_config.py   # Console and rotating-file logging
main.py                 # CLI entry point
future_api.py           # Futures account connection check
test_api.py             # API credential/connectivity diagnostic
requirements.txt
.env.example
```

## Logs and diagnostics

Logs are written to `logs/trading.log`; the rotating handler keeps bounded log files. `future_api.py` checks Futures account access. `test_api.py` is a manual API diagnostic and calls the Binance client account endpoint.

## Limitations

- This is an order-execution example, not a strategy or profitability engine.
- It does not implement a trading signal, portfolio/risk sizing policy, stop-loss strategy or backtesting.
- Validation is basic and does not replace exchange-side precision/filter validation.
- The repository does not include a comprehensive automated test suite. Verify behavior against the testnet before use.
