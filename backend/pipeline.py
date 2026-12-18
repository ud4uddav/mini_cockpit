import pandas as pd


def clean_trades(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Problem 1: remove exact duplicate rows
    df = df.drop_duplicates()

    # Problem 3: make tickers consistent (nokia -> NOKIA)
    df["ticker"] = df["ticker"].str.upper()

    # Problem 2: remove "$", then convert text to numbers
    df["price"] = df["price"].str.replace("$", "", regex=False)
    df["price"] = pd.to_numeric(df["price"])

    # Problem 4: drop rows with no price
    df = df.dropna(subset=["price"])

    # Bonus: turn the date text into real dates
    df["trade_date"] = pd.to_datetime(df["trade_date"])

    return df


if __name__ == "__main__":
    raw = pd.read_csv("data/trades.csv")
    clean = clean_trades(raw)
    print(f"Rows before: {len(raw)}, after: {len(clean)}")
    print(clean.dtypes)
    print(clean)
    