def place_stop_limit_order(client, symbol, side, quantity, price, stop_price):
    logger.info(f"Placing STOP-LIMIT order: {side} {quantity} {symbol} stop={stop_price} limit={price}")
    try:
        order = client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='STOP',
            quantity=quantity,
            price=str(price),
            stopPrice=str(stop_price),
            timeInForce='GTC'
        )
        logger.info(f"Stop-limit order response: {order}")
        return order
    except BinanceAPIException as e:
        logger.error(f"Binance API error: {e}")
        raise
    except BinanceRequestException as e:
        logger.error(f"Network error: {e}")
        raise
    except Exception as e:
        logger.exception("Unexpected error")
        raise