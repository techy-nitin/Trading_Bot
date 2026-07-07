"""
Market Data Module
Binance Futures Testnet Trading Bot
"""

from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.client import BinanceClient
from bot.logging_config import logger
from bot.exceptions import (
    BinanceAPIError,
    NetworkError,
)


class MarketData:

    def __init__(self):
        self.client = BinanceClient().get_client()

    # ======================================================
    # Current Price
    # ======================================================

    def get_price(self, symbol):
        """
        Get latest Futures price.
        """

        try:

            symbol = symbol.upper()

            data = self.client.futures_symbol_ticker(
                symbol=symbol
            )

            logger.info(
                f"Fetched latest price for {symbol}"
            )

            return float(data["price"])

        except BinanceAPIException as e:
            logger.exception(e)
            raise BinanceAPIError(e.message)

        except BinanceRequestException as e:
            logger.exception(e)
            raise NetworkError(str(e))

    # ======================================================
    # Exchange Information
    # ======================================================

    def exchange_info(self):

        try:

            return self.client.futures_exchange_info()

        except BinanceAPIException as e:
            logger.exception(e)
            raise BinanceAPIError(e.message)

        except BinanceRequestException as e:
            logger.exception(e)
            raise NetworkError(str(e))

    # ======================================================
    # Symbol Validation
    # ======================================================

    def symbol_exists(self, symbol):

        symbol = symbol.upper()

        info = self.exchange_info()

        for item in info["symbols"]:

            if item["symbol"] == symbol:
                return True

        return False

    # ======================================================
    # Server Time
    # ======================================================

    def server_time(self):

        try:

            return self.client.futures_time()

        except BinanceAPIException as e:
            logger.exception(e)
            raise BinanceAPIError(e.message)

    # ======================================================
    # 24 Hour Statistics
    # ======================================================

    def ticker_24hr(self, symbol):

        try:

            return self.client.futures_ticker(
                symbol=symbol.upper()
            )

        except BinanceAPIException as e:
            logger.exception(e)
            raise BinanceAPIError(e.message)

    # ======================================================
    # Mark Price
    # ======================================================

    def mark_price(self, symbol):

        try:

            return self.client.futures_mark_price(
                symbol=symbol.upper()
            )

        except BinanceAPIException as e:
            logger.exception(e)
            raise BinanceAPIError(e.message)

    # ======================================================
    # Pretty Price
    # ======================================================

    def print_price(self, symbol):

        price = self.get_price(symbol)

        print("\n")
        print("=" * 60)
        print("CURRENT MARKET PRICE")
        print("=" * 60)
        print(f"Symbol : {symbol.upper()}")
        print(f"Price  : {price}")
        print("=" * 60)

        logger.info(
            f"{symbol.upper()} Current Price : {price}"
        )