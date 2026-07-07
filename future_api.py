from bot.client import BinanceClient

client = BinanceClient().get_client()

try:
    account = client.futures_account()

    print("=" * 50)
    print("CONNECTED TO BINANCE FUTURES TESTNET")
    print("=" * 50)

    print("\nAssets with Balance:\n")

    for asset in account["assets"]:

        if float(asset["walletBalance"]) > 0:

            print(
                f"{asset['asset']:8} "
                f"Wallet: {asset['walletBalance']} "
                f"Available: {asset['availableBalance']}"
            )

except Exception as e:
    print(e)