Trading Bot - Binance Futures Testnet
A professional trading bot for Binance Futures Testnet (USDT-M) with support for MARKET, LIMIT, and STOP-LIMIT orders. Built with clean architecture, comprehensive logging, and robust error handling.

Features
✅ Market Orders (BUY/SELL)

✅ Limit Orders (BUY/SELL)

✅ Stop-Limit Orders (BUY/SELL) (Bonus)

✅ Input validation & error handling

✅ Structured logging to file & console

✅ Mock mode for testing without API keys

✅ Professional CLI with Typer

Prerequisites
Python 3.9+

Binance Futures Testnet account (for real API calls)

VPN (if accessing from Pakistan)

Create virtual environment

bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
Install dependencies

bash
pip install -r requirements.txt
Configure API keys (optional - for real orders)
Create .env file:

text
BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key
Usage
Market Order
bash
# Real order (requires API keys)
python cli.py market BTCUSDT BUY 0.001

# Mock mode
python cli.py market BTCUSDT BUY 0.001 --mock
Limit Order
bash
# Real order
python cli.py limit BTCUSDT SELL 0.001 65000

# Mock mode
python cli.py limit BTCUSDT SELL 0.001 65000 --mock
Stop-Limit Order (Bonus)
bash
# Real order
python cli.py stoplimit BTCUSDT BUY 0.001 65000 64000

# Mock mode
python cli.py stoplimit BTCUSDT BUY 0.001 65000 64000 --mock
Project Structure
text
trading_bot/
├── bot/
│   ├── __init__.py          # Package marker
│   ├── client.py            # Binance client wrapper
│   ├── orders.py            # Order placement logic
│   ├── validators.py        # Input validation
│   └── logger_config.py     # Logging configuration
├── cli.py                   # CLI entry point
├── .env                     # API keys (gitignored)
├── .gitignore
├── requirements.txt
├── trading_bot.log          # Application logs
└── README.md
Logging
All API requests, responses, and errors are logged to trading_bot.log with timestamps and log levels.

Error Handling
Input validation with clear error messages

API error handling (BinanceAPIException)

Network error handling (BinanceRequestException)

Graceful fallback to mock mode

Assumptions
USDT-M futures trading only

GTC (Good-Til-Cancel) for limit orders

Testnet environment only

Valid API keys required for real orders

Note on KYC
Due to Binance Futures Testnet KYC requirements in some regions, a --mock flag is available for demonstration. All code is production-ready and works with valid API keys.