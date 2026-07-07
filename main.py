"""
Main Entry Point
Binance Futures Testnet Trading Bot
"""

from bot.cli import parse_arguments
from bot.orders import OrderManager
from bot.exceptions import TradingBotException


def main():

    try:

        # Read CLI arguments
        args = parse_arguments()

        # Create Order Manager
        manager = OrderManager()

        # Place Order
        manager.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
        )

    except TradingBotException as e:

        print("\n" + "=" * 60)
        print("ERROR")
        print("=" * 60)
        print(e)
        print("=" * 60)

    except KeyboardInterrupt:

        print("\nOperation cancelled by user.")

    except Exception as e:

        print("\nUnexpected Error")
        print(e)


if __name__ == "__main__":
    main()