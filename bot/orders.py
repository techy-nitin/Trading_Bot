"""
Order Management
Binance Futures Testnet Trading Bot
"""

from binance.enums import (
    SIDE_BUY,
    SIDE_SELL,
    FUTURE_ORDER_TYPE_MARKET,
    FUTURE_ORDER_TYPE_LIMIT,
    TIME_IN_FORCE_GTC,
)

from binance.exceptions import (
    BinanceAPIException,
    BinanceRequestException,
)

from bot.client import BinanceClient

from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)

from bot.logging_config import (
    logger,
    log_request,
    log_response,
)

from bot.exceptions import (
    BinanceAPIError,
    NetworkError,
    OrderPlacementError,
)


class OrderManager:

    def __init__(self):

        self.client = BinanceClient().get_client()

    # ==========================================================
    # Main Order Method
    # ==========================================================

    def place_order(
        self,
        symbol,
        side,
        order_type,
        quantity,
        price=None,
    ):

        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)

        if order_type == "LIMIT":
            price = validate_price(price)

        self.print_order_summary(
            symbol,
            side,
            order_type,
            quantity,
            price,
        )

        log_request(
            symbol,
            side,
            order_type,
            quantity,
            price,
        )

        if order_type == "MARKET":

            return self.market_order(
                symbol,
                side,
                quantity,
            )

        return self.limit_order(
            symbol,
            side,
            quantity,
            price,
        )

    # ==========================================================
    # Market Order
    # ==========================================================

    def market_order(
        self,
        symbol,
        side,
        quantity,
    ):

        try:

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=FUTURE_ORDER_TYPE_MARKET,
                quantity=quantity,
            )

            log_response(response)

            self.print_order_response(response)

            self.display_success()

            return response

        except BinanceAPIException as e:

            logger.exception(e)

            raise BinanceAPIError(e.message)

        except BinanceRequestException as e:

            logger.exception(e)

            raise NetworkError(str(e))

        except Exception as e:

            logger.exception(e)

            raise OrderPlacementError(str(e))

    # ==========================================================
    # Limit Order
    # ==========================================================

    def limit_order(
        self,
        symbol,
        side,
        quantity,
        price,
    ):

        try:

            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=FUTURE_ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=str(price),
                timeInForce=TIME_IN_FORCE_GTC,
            )

            log_response(response)

            self.print_order_response(response)

            self.display_success()

            return response

        except BinanceAPIException as e:

            logger.exception(e)

            raise BinanceAPIError(e.message)

        except BinanceRequestException as e:

            logger.exception(e)

            raise NetworkError(str(e))

        except Exception as e:

            logger.exception(e)

            raise OrderPlacementError(str(e))


            # ==========================================================
    # Get Order Details
    # ==========================================================

    def get_order(
        self,
        symbol,
        order_id,
    ):

        try:

            response = self.client.futures_get_order(
                symbol=symbol.upper(),
                orderId=order_id,
            )

            logger.info(
                f"Fetched Order : {order_id}"
            )

            return response

        except BinanceAPIException as e:

            logger.exception(e)

            raise BinanceAPIError(e.message)

        except BinanceRequestException as e:

            logger.exception(e)

            raise NetworkError(str(e))

    # ==========================================================
    # Cancel Order
    # ==========================================================

    def cancel_order(
        self,
        symbol,
        order_id,
    ):

        try:

            response = self.client.futures_cancel_order(
                symbol=symbol.upper(),
                orderId=order_id,
            )

            logger.info(
                f"Cancelled Order : {order_id}"
            )

            return response

        except BinanceAPIException as e:

            logger.exception(e)

            raise BinanceAPIError(e.message)

        except BinanceRequestException as e:

            logger.exception(e)

            raise NetworkError(str(e))

    # ==========================================================
    # Open Orders
    # ==========================================================

    def get_open_orders(
        self,
        symbol=None,
    ):

        try:

            if symbol:

                response = self.client.futures_get_open_orders(
                    symbol=symbol.upper(),
                )

            else:

                response = self.client.futures_get_open_orders()

            logger.info("Fetched Open Orders")

            return response

        except BinanceAPIException as e:

            logger.exception(e)

            raise BinanceAPIError(e.message)

        except BinanceRequestException as e:

            logger.exception(e)

            raise NetworkError(str(e))

    # ==========================================================
    # Current Positions
    # ==========================================================

    def get_positions(self):

        try:

            positions = self.client.futures_position_information()

            active_positions = []

            for position in positions:

                amount = float(position["positionAmt"])

                if amount != 0:

                    active_positions.append(position)

            logger.info(
                f"Active Positions : {len(active_positions)}"
            )

            return active_positions

        except BinanceAPIException as e:

            logger.exception(e)

            raise BinanceAPIError(e.message)

        except BinanceRequestException as e:

            logger.exception(e)

            raise NetworkError(str(e))

    # ==========================================================
    # Account Information
    # ==========================================================

    def account_information(self):

        try:

            return self.client.futures_account()

        except BinanceAPIException as e:

            logger.exception(e)

            raise BinanceAPIError(e.message)

        except BinanceRequestException as e:

            logger.exception(e)

            raise NetworkError(str(e))

    # ==========================================================
    # Account Balance
    # ==========================================================

    def account_balance(self):

        try:

            balances = self.client.futures_account_balance()

            logger.info("Fetched Futures Account Balance")

            return balances

        except BinanceAPIException as e:

            logger.exception(e)

            raise BinanceAPIError(e.message)

        except BinanceRequestException as e:

            logger.exception(e)

            raise NetworkError(str(e))

            # ==========================================================
    # Print Order Request Summary
    # ==========================================================

    def print_order_summary(
        self,
        symbol,
        side,
        order_type,
        quantity,
        price=None,
    ):

        print("\n")
        print("=" * 60)
        print("ORDER REQUEST SUMMARY")
        print("=" * 60)
        print(f"Symbol      : {symbol}")
        print(f"Side        : {side}")
        print(f"Order Type  : {order_type}")
        print(f"Quantity    : {quantity}")

        if price is not None:
            print(f"Price       : {price}")

        print("=" * 60)

    # ==========================================================
    # Print Order Response
    # ==========================================================

    def print_order_response(self, response):

        avg_price = self.calculate_average_price(response)

        print("\n")
        print("=" * 60)
        print("ORDER RESPONSE")
        print("=" * 60)
        print(f"Order ID        : {response.get('orderId')}")
        print(f"Client Order ID : {response.get('clientOrderId')}")
        print(f"Symbol          : {response.get('symbol')}")
        print(f"Side            : {response.get('side')}")
        print(f"Type            : {response.get('type')}")
        print(f"Status          : {response.get('status')}")
        print(f"Original Qty    : {response.get('origQty')}")
        print(f"Executed Qty    : {response.get('executedQty')}")
        print(f"Average Price   : {avg_price}")
        print("=" * 60)

        logger.info("=" * 60)
        logger.info("ORDER RESPONSE")
        logger.info(f"Order ID : {response.get('orderId')}")
        logger.info(f"Status   : {response.get('status')}")
        logger.info(f"Executed : {response.get('executedQty')}")
        logger.info(f"Avg Price: {avg_price}")
        logger.info("=" * 60)

    # ==========================================================
    # Calculate Average Price
    # ==========================================================

    def calculate_average_price(self, response):

        avg_price = response.get("avgPrice")

        if avg_price not in (
            None,
            "",
            "0",
            "0.0",
        ):
            return avg_price

        price = response.get("price")

        if price not in (
            None,
            "",
            "0",
            "0.0",
        ):
            return price

        fills = response.get("fills")

        if fills:

            total_qty = 0.0
            total_cost = 0.0

            for fill in fills:

                qty = float(fill["qty"])
                fill_price = float(fill["price"])

                total_qty += qty
                total_cost += qty * fill_price

            if total_qty > 0:

                return round(
                    total_cost / total_qty,
                    4,
                )

        return "N/A"

    # ==========================================================
    # Display Success
    # ==========================================================

    def display_success(self):

        print("\n")
        print("=" * 60)
        print("SUCCESS")
        print("Order placed successfully.")
        print("=" * 60)

        logger.info("Order placed successfully.")

    # ==========================================================
    # Display Failure
    # ==========================================================

    def display_failure(
        self,
        message,
    ):

        print("\n")
        print("=" * 60)
        print("FAILED")
        print(message)
        print("=" * 60)

        logger.error(message)