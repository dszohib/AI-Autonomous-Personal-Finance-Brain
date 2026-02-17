import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier

from feature_engineering import create_features

def train_models():
    if not os.path.exists("data/transactions.csv"):
        raise FileNotFoundError("❌ transactions.csv missing. Run generate_transactions.py first.")

    os.makedirs("models", exist_ok=True)

    df = pd.read_csv("data/transactions.csv")
    df = create_features(df)

    # Encode categorical features
    category_enc = LabelEncoder()
    merchant_enc = LabelEncoder()
    method_enc = LabelEncoder()

    df["category_enc"] = category_enc.fit_transform(df["category"])
    df["merchant_enc"] = merchant_enc.fit_transform(df["merchant"])
    df["method_enc"] = method_enc.fit_transform(df["payment_method"])

    features = [
        "amount", "balance_after", "day", "month", "weekday",
        "is_weekend", "is_debit", "high_amount_flag",
        "category_enc", "merchant_enc", "method_enc"
    ]

    X = df[features]
    y = df["fraud_flag"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.25, random_state=42
    )

    fraud_model = RandomForestClassifier(
        n_estimators=300,
        max_depth=12,
        random_state=42
    )

    fraud_model.fit(X_train, y_train)

    joblib.dump(fraud_model, "models/fraud_model.pkl")
    joblib.dump(scaler, "models/scaler.pkl")
    joblib.dump(category_enc, "models/category_encoder.pkl")
    joblib.dump(merchant_enc, "models/merchant_encoder.pkl")
    joblib.dump(method_enc, "models/method_encoder.pkl")

    print("✅ Fraud detection model trained & saved successfully.")

if __name__ == "__main__":
    train_models()
