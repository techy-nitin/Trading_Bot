"""
Custom Exceptions
Binance Futures Testnet Trading Bot
"""


class TradingBotException(Exception):
    """
    Base exception for the Trading Bot.
    """

    def __init__(self, message="Trading Bot Error"):
        super().__init__(message)
        self.message = message

    def __str__(self):
        return self.message


# ======================================================
# Validation Errors
# ======================================================

class ValidationError(TradingBotException):
    """
    Base validation error.
    """

    def __init__(self, message="Validation Error"):
        super().__init__(message)


class InvalidSymbolError(ValidationError):
    """
    Invalid trading symbol.
    """

    def __init__(self, symbol):
        super().__init__(
            f"Invalid trading symbol: {symbol}"
        )


class InvalidSideError(ValidationError):
    """
    Invalid BUY / SELL.
    """

    def __init__(self, side):
        super().__init__(
            f"Invalid side '{side}'. Allowed values are BUY or SELL."
        )


class InvalidOrderTypeError(ValidationError):
    """
    Invalid MARKET / LIMIT.
    """

    def __init__(self, order_type):
        super().__init__(
            f"Invalid order type '{order_type}'. Allowed values are MARKET or LIMIT."
        )


class InvalidQuantityError(ValidationError):
    """
    Invalid quantity.
    """

    def __init__(self, quantity):
        super().__init__(
            f"Invalid quantity '{quantity}'. Quantity must be greater than zero."
        )


class InvalidPriceError(ValidationError):
    """
    Invalid limit price.
    """

    def __init__(self, price):
        super().__init__(
            f"Invalid price '{price}'. Price must be greater than zero."
        )


# ======================================================
# Binance Errors
# ======================================================

class BinanceAPIError(TradingBotException):
    """
    Binance API returned an error.
    """

    def __init__(self, message):
        super().__init__(
            f"Binance API Error: {message}"
        )


class NetworkError(TradingBotException):
    """
    Network connection error.
    """

    def __init__(self, message):
        super().__init__(
            f"Network Error: {message}"
        )


class AuthenticationError(TradingBotException):
    """
    API authentication failed.
    """

    def __init__(self):
        super().__init__(
            "Authentication failed. Please check your API Key and Secret."
        )


# ======================================================
# Order Errors
# ======================================================

class OrderPlacementError(TradingBotException):
    """
    Failed to place order.
    """

    def __init__(self, message):
        super().__init__(
            f"Order Placement Failed: {message}"
        )


class OrderCancellationError(TradingBotException):
    """
    Failed to cancel order.
    """

    def __init__(self, message):
        super().__init__(
            f"Order Cancellation Failed: {message}"
        )


class OrderNotFoundError(TradingBotException):
    """
    Order not found.
    """

    def __init__(self, order_id):
        super().__init__(
            f"Order '{order_id}' not found."
        )


# ======================================================
# Account Errors
# ======================================================

class InsufficientMarginError(TradingBotException):
    """
    Margin not sufficient.
    """

    def __init__(self):
        super().__init__(
            "Insufficient margin to place this order."
        )


class ConfigurationError(TradingBotException):
    """
    Invalid configuration.
    """

    def __init__(self, message):
        super().__init__(
            f"Configuration Error: {message}"
        )