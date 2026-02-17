import os
import random
import pandas as pd
from datetime import datetime, timedelta

def generate_transactions(output_path="data/transactions.csv", n_rows=5000):
    os.makedirs("data", exist_ok=True)

    categories = ["Salary", "Rent", "Groceries", "EMI", "Shopping", "Dining", "Fuel", "Investment", "UPI Transfer", "International Transfer"]
    payment_methods = ["UPI", "Debit Card", "Credit Card", "Bank Transfer", "Cash"]
    merchants = ["Amazon", "Flipkart", "Zomato", "Swiggy", "Shell Petrol", "BigBasket", "Netflix", "Apple Store", "Google Pay", "Paytm", "Bank EMI"]

    start_date = datetime.now() - timedelta(days=365)

    data = []

    balance = 50000

    for i in range(n_rows):
        date = start_date + timedelta(days=random.randint(0, 365))
        category = random.choice(categories)

        if category == "Salary":
            amount = random.randint(40000, 120000)
            txn_type = "credit"
        elif category == "Rent":
            amount = random.randint(8000, 30000)
            txn_type = "debit"
        elif category == "EMI":
            amount = random.randint(3000, 25000)
            txn_type = "debit"
        elif category == "International Transfer":
            amount = random.randint(5000, 100000)
            txn_type = "debit"
        else:
            amount = random.randint(50, 8000)
            txn_type = "debit"

        # Fraud injection logic (rare big suspicious txn)
        fraud_flag = 0
        if category in ["International Transfer", "UPI Transfer"] and amount > 50000 and random.random() < 0.25:
            fraud_flag = 1

        method = random.choice(payment_methods)
        merchant = random.choice(merchants)

        if txn_type == "debit":
            balance -= amount
        else:
            balance += amount

        if balance < 0:
            balance = random.randint(1000, 15000)

        data.append({
            "transaction_id": i + 1,
            "date": date.strftime("%Y-%m-%d"),
            "category": category,
            "merchant": merchant,
            "payment_method": method,
            "transaction_type": txn_type,
            "amount": amount,
            "balance_after": balance,
            "fraud_flag": fraud_flag
        })

    df = pd.DataFrame(data).sort_values("date")
    df.to_csv(output_path, index=False)

    print(f"✅ Transactions dataset generated: {output_path}")
    print("Rows:", len(df))

if __name__ == "__main__":
    generate_transactions()
