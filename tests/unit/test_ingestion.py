def test_trade_loading():
    from src.ingestion.loader import load_historical_trades
    trades = load_historical_trades(7)
    assert isinstance(trades, list)
