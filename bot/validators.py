"""
Input Validation
Binance Futures Testnet Trading Bot
"""

from bot.config import (
    ORDER_SIDES,
    ORDER_TYPES,
)

from bot.exceptions import (
    InvalidSymbolError,
    InvalidSideError,
    InvalidOrderTypeError,
    InvalidQuantityError,
    InvalidPriceError,
)


def validate_symbol(symbol: str):
    """
    Validate trading symbol.
    Example: BTCUSDT
    """

    if symbol is None:
        raise InvalidSymbolError(symbol)

    symbol = symbol.strip().upper()

    if len(symbol) < 6:
        raise InvalidSymbolError(symbol)

    if " " in symbol:
        raise InvalidSymbolError(symbol)

    return symbol


def validate_side(side: str):
    """
    Validate BUY / SELL
    """

    if side is None:
        raise InvalidSideError(side)

    side = side.strip().upper()

    if side not in ORDER_SIDES:
        raise InvalidSideError(side)

    return side


def validate_order_type(order_type: str):
    """
    Validate MARKET / LIMIT
    """

    if order_type is None:
        raise InvalidOrderTypeError(order_type)

    order_type = order_type.strip().upper()

    if order_type not in ORDER_TYPES:
        raise InvalidOrderTypeError(order_type)

    return order_type


def validate_quantity(quantity):
    """
    Validate order quantity.
    """

    try:

        quantity = float(quantity)

        if quantity <= 0:
            raise InvalidQuantityError(quantity)

        return quantity

    except (TypeError, ValueError):
        raise InvalidQuantityError(quantity)


def validate_price(price):
    """
    Validate limit order price.
    """

    try:

        price = float(price)

        if price <= 0:
            raise InvalidPriceError(price)

        return price

    except (TypeError, ValueError):
        raise InvalidPriceError(price)


def validate_limit_order(price):
    """
    Price must exist for LIMIT order.
    """

    if price is None:
        raise InvalidPriceError(price)

    return validate_price(price)


def validate_market_order(price):
    """
    MARKET order should not require price.
    """

    return True