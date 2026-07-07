"""
Configuration File
Binance Futures Testnet Trading Bot
"""

import os
from dotenv import load_dotenv

# ============================================
# Load Environment Variables
# ============================================

load_dotenv()

# ============================================
# API Credentials
# ============================================

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_SECRET_KEY")

if not API_KEY:
    raise ValueError(
        "BINANCE_API_KEY not found in .env"
    )

if not API_SECRET:
    raise ValueError(
        "BINANCE_SECRET_KEY not found in .env"
    )

# ============================================
# Binance Futures Testnet
# ============================================

BASE_URL = "https://testnet.binancefuture.com"

# ============================================
# Logging
# ============================================

LOG_DIRECTORY = "logs"

LOG_FILE = os.path.join(
    LOG_DIRECTORY,
    "trading.log"
)

# ============================================
# Trading Configuration
# ============================================

ORDER_TYPES = [
    "MARKET",
    "LIMIT",
]

ORDER_SIDES = [
    "BUY",
    "SELL",
]

TIME_IN_FORCE = "GTC"

REQUEST_TIMEOUT = 30

# ============================================
# Application
# ============================================

APP_NAME = "Binance Futures Testnet Trading Bot"

VERSION = "1.0.0"

ENVIRONMENT = "TESTNET"

# ============================================
# Precision
# ============================================

DEFAULT_PRICE_PRECISION = 2

DEFAULT_QUANTITY_PRECISION = 3

# ============================================
# Retry
# ============================================

MAX_RETRIES = 3

RETRY_DELAY = 2