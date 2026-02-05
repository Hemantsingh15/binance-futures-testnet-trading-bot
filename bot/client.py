from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

def get_client():
    client = Client(
        api_key=os.getenv("BINANCE_API_KEY"),
        api_secret=os.getenv("BINANCE_API_SECRET")
    )

    # Binance Futures Testnet URL
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
    return client
