"""
Logging Configuration
Binance Futures Testnet Trading Bot
"""

import logging
import os
from logging.handlers import RotatingFileHandler

from bot.config import (
    LOG_DIRECTORY,
    LOG_FILE,
)


def setup_logger():
    """
    Configure application logger.
    """

    # Create logs directory
    os.makedirs(LOG_DIRECTORY, exist_ok=True)

    logger = logging.getLogger("TradingBot")

    # Prevent duplicate handlers
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(filename)s:%(lineno)d | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # ==========================================
    # File Logger
    # ==========================================

    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=5 * 1024 * 1024,   # 5 MB
        backupCount=5,
        encoding="utf-8",
    )

    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)

    # ==========================================
    # Console Logger
    # ==========================================

    console_handler = logging.StreamHandler()

    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    # ==========================================
    # Add Handlers
    # ==========================================

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    logger.propagate = False

    logger.info("=" * 70)
    logger.info("Trading Bot Logger Started")
    logger.info("=" * 70)

    return logger


# Global Logger
logger = setup_logger()


# ======================================================
# Helper Logging Functions
# ======================================================

def log_request(symbol, side, order_type, quantity, price=None):
    """
    Log order request.
    """

    logger.info("NEW ORDER REQUEST")
    logger.info(f"Symbol      : {symbol}")
    logger.info(f"Side        : {side}")
    logger.info(f"Order Type  : {order_type}")
    logger.info(f"Quantity    : {quantity}")

    if price is not None:
        logger.info(f"Price       : {price}")

    logger.info("-" * 70)


def log_response(response):
    """
    Log Binance response.
    """

    logger.info("ORDER RESPONSE")

    logger.info(f"Order ID        : {response.get('orderId')}")
    logger.info(f"Status          : {response.get('status')}")
    logger.info(f"Client Order ID : {response.get('clientOrderId')}")
    logger.info(f"Executed Qty    : {response.get('executedQty')}")
    logger.info(f"Average Price   : {response.get('avgPrice')}")

    logger.info("-" * 70)


def log_error(error):
    """
    Log exceptions.
    """

    logger.exception(error)