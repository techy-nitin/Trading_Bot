import os
from dotenv import load_dotenv
from binance.client import Client

load_dotenv()

api_key = os.getenv("BINANCE_API_KEY")
secret_key = os.getenv("BINANCE_SECRET_KEY")

print("Key exists:", api_key is not None)
print("Secret exists:", secret_key is not None)

client = Client(api_key, secret_key, testnet=True)

try:
    account = client.get_account()
    print("✅ API Connection Successful")
    print(account["accountType"])

except Exception as e:
    print("❌ API Error:")
    print(e)