# Binance Futures Testnet Trading Bot

A Python-based CLI application for trading on the Binance Futures Testnet. This bot supports Market and Limit orders, includes comprehensive logging, and features an interactive terminal interface.

## Features

- **Order Placement**: Place BUY/SELL orders (MARKET and LIMIT).
- **Market Data**: Check real-time symbol prices (e.g., BTCUSDT).
- **Account Info**: detailed USDT balance checks.
- **Robustness**: Error handling for API failures and network issues.
- **Logging**: Detailed logs of all requests/responses in `trading_bot.log`.
- **Interactive CLI**: Rich, menu-driven interface using `questionary`.

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Credentials**:
   - Register at [Binance Futures Testnet](https://testnet.binancefuture.com/en/futures).
   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Open `.env` and paste your API Key and Secret.

## How to Run

Execute the module as a script:

```bash
python -m trading_bot.cli
```

## Structure

- `trading_bot/client.py`: Handles all interaction with the Binance API.
- `trading_bot/cli.py`: User Interface logic.
- `trading_bot/utils.py`: Logging configuration.
- `trading_bot/config.py`: Environment variable management.

## Assumptions

- You are using the Testnet (URLs are hardcoded for `testnet=True` via the library).
- Default asset for balance checking is USDT.
- TimeInForce for Limit orders is set to GTC (Good Till Cancel).
