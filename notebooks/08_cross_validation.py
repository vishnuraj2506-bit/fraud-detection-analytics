import pandas as pd

# Load dataset
df = pd.read_csv("dataset/creditcard.csv")

# Transaction summary
summary = df.groupby("Class").agg(
    transaction_count=("Amount", "count"),
    total_amount=("Amount", "sum"),
    average_amount=("Amount", "mean")
)

# Fraud rate
fraud_rate = (df["Class"].sum() / len(df)) * 100

print("TRANSACTION SUMMARY")
print(summary.round(2))

print("\nFRAUD RATE")
print(f"{fraud_rate:.5f}%")