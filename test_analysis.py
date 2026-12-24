from src.analysis import load_trade_data, load_korea_exports

def test_trade_dataset():
    df = load_trade_data()
    assert not df.empty
    assert {"year", "reporter", "partner", "hs_code", "trade_value_usd_thousands"}.issubset(df.columns)

def test_export_dataset():
    df = load_korea_exports()
    assert {"year", "exports_value", "unit"}.issubset(df.columns)
    assert df["year"].is_monotonic_increasing
