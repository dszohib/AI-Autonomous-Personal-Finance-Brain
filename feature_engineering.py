import pandas as pd

def create_features(df: pd.DataFrame) -> pd.DataFrame:
    df["date"] = pd.to_datetime(df["date"])

    df["day"] = df["date"].dt.day
    df["month"] = df["date"].dt.month
    df["year"] = df["date"].dt.year
    df["weekday"] = df["date"].dt.weekday

    df["is_weekend"] = df["weekday"].apply(lambda x: 1 if x >= 5 else 0)

    # Encode transaction type
    df["is_debit"] = df["transaction_type"].apply(lambda x: 1 if x == "debit" else 0)

    # Risk-based feature
    df["high_amount_flag"] = df["amount"].apply(lambda x: 1 if x > 25000 else 0)

    return df
