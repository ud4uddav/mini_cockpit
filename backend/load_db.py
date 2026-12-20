import sqlite3

import pandas as pd

from pipeline import clean_trades

DB_PATH = "data/cockpit.db"


def load_trades() -> None:
    raw = pd.read_csv("data/trades.csv")
    clean = clean_trades(raw)

    # SQLite has no date type, so store dates as text like 2026-11-03
    clean["trade_date"] = clean["trade_date"].dt.strftime("%Y-%m-%d")

    with sqlite3.connect(DB_PATH) as conn:
        clean.to_sql("trades", conn, if_exists="replace", index=False)

    print(f"Loaded {len(clean)} trades into {DB_PATH}")


if __name__ == "__main__":
    load_trades()

    