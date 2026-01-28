from binance.client import Client
from binance.exceptions import BinanceAPIException
from .config import BINANCE_TESTNET_API_KEY, BINANCE_TESTNET_API_SECRET
from .utils import logger

class BinanceClient:
    def __init__(self):
        self.api_key = BINANCE_TESTNET_API_KEY
        self.api_secret = BINANCE_TESTNET_API_SECRET
        
        if not self.api_key or not self.api_secret:
            logger.error("API credentials missing. Cannot initialize BinanceClient.")
            raise ValueError("API credentials missing.")

        try:
            # Initialize the client for Testnet
            self.client = Client(self.api_key, self.api_secret, testnet=True)
            logger.info("Successfully initialized Binance Client (Testnet).")
        except Exception as e:
            logger.exception(f"Failed to initialize Binance Client: {e}")
            raise

    def get_account_balance(self, asset="USDT"):
        """
        Retrieves the balance of a specific asset in the Futures wallet.
        """
        logger.info(f"Fetching account balance for {asset}...")
        try:
            # Futures account info
            info = self.client.futures_account_balance()
            for balance in info:
                if balance["asset"] == asset:
                    logger.info(f"Balance for {asset}: {balance['balance']}")
                    return float(balance["balance"])
            
            logger.warning(f"Asset {asset} not found in account balance.")
            return 0.0
        except BinanceAPIException as e:
            logger.error(f"Binance API Error (get_account_balance): {e.message}")
            raise
        except Exception as e:
            logger.exception(f"Unexpected error (get_account_balance): {e}")
            raise

    def get_symbol_price(self, symbol):
        """
        Retrieves the current price of a symbol.
        """
        logger.info(f"Fetching price for {symbol}...")
        try:
            ticker = self.client.futures_symbol_ticker(symbol=symbol)
            price = float(ticker['price'])
            logger.info(f"Current price for {symbol}: {price}")
            return price
        except BinanceAPIException as e:
            logger.error(f"Binance API Error (get_symbol_price): {e.message}")
            raise
        except Exception as e:
            logger.exception(f"Unexpected error (get_symbol_price): {e}")
            raise

    def place_order(self, symbol, side, order_type, quantity, price=None):
        """
        Places a futures order.
        
        :param symbol: Trading symbol (e.g., 'BTCUSDT')
        :param side: 'BUY' or 'SELL'
        :param order_type: 'MARKET' or 'LIMIT'
        :param quantity: Order quantity
        :param price: Order price (required for LIMIT orders)
        """
        logger.info(f"Placing {side} {order_type} order for {quantity} {symbol} at {price if price else 'MARKET'}...")
        
        try:
            if order_type.upper() == "LIMIT":
                if not price:
                    raise ValueError("Price is required for LIMIT orders.")
                
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side.upper(),
                    type="LIMIT",
                    timeInForce="GTC", # Good Till Cancel
                    quantity=quantity,
                    price=str(price)
                )
            elif order_type.upper() == "MARKET":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side.upper(),
                    type="MARKET",
                    quantity=quantity
                )
            else:
                raise ValueError(f"Unsupported order type: {order_type}")

            logger.info(f"Order placed successfully: ID {order.get('orderId')}, Status {order.get('status')}")
            # Log full response implementation detail
            logger.debug(f"Full Order Response: {order}")
            
            return order

        except BinanceAPIException as e:
            logger.error(f"Binance API Error (place_order): {e.message}")
            raise
        except Exception as e:
            logger.exception(f"Unexpected error (place_order): {e}")
            raise
