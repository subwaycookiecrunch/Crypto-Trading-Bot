import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

BINANCE_TESTNET_API_KEY = os.getenv("BINANCE_TESTNET_API_KEY")
BINANCE_TESTNET_API_SECRET = os.getenv("BINANCE_TESTNET_API_SECRET")

if not BINANCE_TESTNET_API_KEY or not BINANCE_TESTNET_API_SECRET:
    print("WARNING: BINANCE_TESTNET_API_KEY or BINANCE_TESTNET_API_SECRET not found in environment variables.")
    print("Please ensure you have a .env file with these keys.")
