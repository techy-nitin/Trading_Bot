# Binance Futures Testnet Trading Bot

## Overview

This project is a Python-based trading bot developed for Binance USDT-M Futures Testnet.

The application allows users to place both Market and Limit orders through a command-line interface (CLI). It also validates user input, logs API requests and responses, and handles exceptions gracefully.

---

## Features

- Place MARKET orders
- Place LIMIT orders
- BUY and SELL support
- Binance Futures Testnet integration
- Command Line Interface (CLI)
- Input validation
- Logging to log file
- Exception handling
- Clean and modular project structure

---

## Technologies Used

- Python 3.x
- python-binance
- python-dotenv

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── config.py
│   ├── orders.py
│   ├── validators.py
│   ├── exceptions.py
│   ├── logging_config.py
│   ├── cli.py
│   ├── market_data.py
│   └── __init__.py
│
├── logs/
│   └── trading.log
│
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```

---

# Setup

## 1. Clone the repository

```bash
git clone <repository-url>
```

or download the ZIP file.

---

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Create a .env file

Create a file named `.env` in the project root.

Example:

```env
BINANCE_API_KEY=YOUR_BINANCE_TESTNET_API_KEY
BINANCE_SECRET_KEY=YOUR_BINANCE_TESTNET_SECRET_KEY
```

---

## 4. Generate Binance Testnet API Keys

Use Binance Futures Testnet to generate your API credentials.

---

## Running the Application

### MARKET BUY

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

### MARKET SELL

```bash
python main.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

---

### LIMIT BUY

```bash
python main.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 90000
```

---

### LIMIT SELL

```bash
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 130000
```

---

## Output

The application prints:

- Order Request Summary
- Order Response
- Order ID
- Order Status
- Executed Quantity
- Average Price
- Success or Failure Message

---

## Logging

All API requests, responses, and errors are stored in:

```
logs/trading.log
```

---

## Assumptions

- The user has a Binance Futures Testnet account.
- Valid Testnet API credentials are configured in the `.env` file.
- Internet connectivity is available.
- Only MARKET and LIMIT orders are supported.
- Orders are executed on Binance USDT-M Futures Testnet.

---

## Requirements

- Python 3.10 or later
- python-binance
- python-dotenv

Install using:

```bash
pip install -r requirements.txt
```

---

## Author

Nitin Sharma