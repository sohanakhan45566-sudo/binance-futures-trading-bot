import os
from binance.client import Client
from dotenv import load_dotenv
from bot.logger_config import logger

load_dotenv()

class BinanceFuturesClient:
    def __init__(self):
        self.api_key = os.getenv('BINANCE_API_KEY')
        self.secret_key = os.getenv('BINANCE_SECRET_KEY')
        if not self.api_key or not self.secret_key:
            logger.error("API keys not found in .env")
            raise ValueError("Set BINANCE_API_KEY and BINANCE_SECRET_KEY in .env")
        
        self.client = Client(self.api_key, self.secret_key, testnet=True)
        logger.info("Binance Futures Testnet client initialized.")
    
    def get_client(self):
        return self.client