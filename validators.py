def validate_symbol(symbol: str):
    symbol = symbol.upper()
    if not symbol.endswith('USDT'):
        raise ValueError(f"Invalid symbol {symbol}. Must be like BTCUSDT.")
    return symbol

def validate_side(side: str):
    side = side.upper()
    if side not in ('BUY', 'SELL'):
        raise ValueError("Side must be BUY or SELL.")
    return side

def validate_quantity(qty):
    try:
        qty = float(qty)
    except:
        raise ValueError("Quantity must be a number.")
    if qty <= 0:
        raise ValueError("Quantity must be positive.")
    return qty

def validate_price(price):
    try:
        price = float(price)
    except:
        raise ValueError("Price must be a number.")
    if price <= 0:
        raise ValueError("Price must be positive.")
    return price