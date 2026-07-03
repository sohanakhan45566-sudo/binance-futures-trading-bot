from bot.orders import place_market_order, place_limit_order, place_stop_limit_order, place_mock_order

@app.command()
def stoplimit(symbol: str, side: str, quantity: float, price: float, stop_price: float, mock: bool = typer.Option(False, "--mock", help="Run in mock mode without API")):
    """Place a STOP-LIMIT order."""
    try:
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        quantity = validate_quantity(quantity)
        price = validate_price(price)
        stop_price = validate_price(stop_price)
    except ValueError as e:
        typer.echo(f"❌ Input Error: {e}")
        raise typer.Exit(code=1)
    
    typer.echo(f"\n📋 ORDER SUMMARY")
    typer.echo(f"   Type:       STOP-LIMIT")
    typer.echo(f"   Symbol:     {symbol}")
    typer.echo(f"   Side:       {side}")
    typer.echo(f"   Qty:        {quantity}")
    typer.echo(f"   Stop Price: {stop_price} USDT")
    typer.echo(f"   Limit Price:{price} USDT")
    
    if mock:
        typer.echo(f"\n🔶 Running in MOCK mode...")
        order = place_mock_order(symbol, side, 'STOP_LIMIT', quantity, price)
        order['stopPrice'] = str(stop_price)
    else:
        typer.echo(f"\n🔷 Connecting to Binance Futures Testnet...")
        try:
            client_wrapper = BinanceFuturesClient()
            client = client_wrapper.get_client()
            order = place_stop_limit_order(client, symbol, side, quantity, price, stop_price)
        except Exception as e:
            typer.echo(f"\n❌ Order failed: {e}")
            typer.echo(f"\n💡 Try with --mock flag")
            raise typer.Exit(code=1)
    
    typer.echo(f"\n✅ ORDER RESULT")
    typer.echo(f"   Order ID:      {order['orderId']}")
    typer.echo(f"   Status:        {order['status']}")
    typer.echo(f"   Type:          {order.get('type', 'N/A')}")