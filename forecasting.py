import os
import pandas as pd

def forecast_monthly_spending(output_file="outputs/monthly_forecast.csv"):
    os.makedirs("outputs", exist_ok=True)

    df = pd.read_csv("data/transactions.csv")
    df["date"] = pd.to_datetime(df["date"])

    df_debit = df[df["transaction_type"] == "debit"].copy()

    monthly_spending = df_debit.groupby(df_debit["date"].dt.to_period("M"))["amount"].sum().reset_index()
    monthly_spending["date"] = monthly_spending["date"].astype(str)

    # Simple forecast: average last 3 months
    if len(monthly_spending) >= 3:
        forecast_value = monthly_spending["amount"].tail(3).mean()
    else:
        forecast_value = monthly_spending["amount"].mean()

    future_month = (pd.Period(monthly_spending["date"].iloc[-1]) + 1).strftime("%Y-%m")
    forecast_df = pd.DataFrame([{
        "forecast_month": future_month,
        "predicted_spending": round(forecast_value, 2)
    }])

    forecast_df.to_csv(output_file, index=False)

    print(f"✅ Monthly spending forecast saved: {output_file}")
    return forecast_df

if __name__ == "__main__":
    forecast_monthly_spending()
