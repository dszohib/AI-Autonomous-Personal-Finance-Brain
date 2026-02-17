import os
import pandas as pd
import joblib
from feature_engineering import create_features

def detect_fraud(output_file="outputs/fraud_alerts.csv"):
    os.makedirs("outputs", exist_ok=True)

    df = pd.read_csv("data/transactions.csv")
    df = create_features(df)

    fraud_model = joblib.load("models/fraud_model.pkl")
    scaler = joblib.load("models/scaler.pkl")

    category_enc = joblib.load("models/category_encoder.pkl")
    merchant_enc = joblib.load("models/merchant_encoder.pkl")
    method_enc = joblib.load("models/method_encoder.pkl")

    df["category_enc"] = category_enc.transform(df["category"])
    df["merchant_enc"] = merchant_enc.transform(df["merchant"])
    df["method_enc"] = method_enc.transform(df["payment_method"])

    features = [
        "amount", "balance_after", "day", "month", "weekday",
        "is_weekend", "is_debit", "high_amount_flag",
        "category_enc", "merchant_enc", "method_enc"
    ]

    X = scaler.transform(df[features])

    if len(fraud_model.classes_) == 1:
        df["fraud_probability"] = 0.0
    else:
        df["fraud_probability"] = fraud_model.predict_proba(X)[:, 1] * 100

    suspicious_df = df[df["fraud_probability"] > 60].copy()
    suspicious_df.to_csv(output_file, index=False)

    print(f"✅ Fraud alerts saved: {output_file}")
    print("Suspicious transactions:", len(suspicious_df))

    return df

if __name__ == "__main__":
    detect_fraud()
