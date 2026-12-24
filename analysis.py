from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"

def load_trade_data():
    df = pd.read_csv(DATA / "india_korea_hs330499_trade.csv")
    df["trade_value_usd_mn"] = df["trade_value_usd_thousands"] / 1000
    return df.sort_values("year")

def load_korea_exports():
    return pd.read_csv(DATA / "south_korea_cosmetics_exports.csv").sort_values("year")

def load_template(filename):
    return pd.read_csv(ROOT / "data" / "raw" / filename)
