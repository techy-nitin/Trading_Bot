"""
Binance Client
Creates a single Binance Futures Testnet client.
"""

from binance.client import Client

from bot.config import (
    API_KEY,
    API_SECRET,
    BASE_URL,
)


class BinanceClient:
    """
    Singleton Binance Client
    """

    _client = None

    def __init__(self):

        if BinanceClient._client is None:

            client = Client(
                API_KEY,
                API_SECRET,
                testnet=True,
            )

            # Binance USDT-M Futures Testnet
            client.FUTURES_URL = f"{BASE_URL}/fapi"

            BinanceClient._client = client

    def get_client(self):
        """
        Return Binance client instance.
        """
        return BinanceClient._client

    @classmethod
    def close(cls):
        """
        Destroy client instance.
        """
        cls._client = None