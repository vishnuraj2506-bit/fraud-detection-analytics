
# =====================================================
# DAY 5: FRAUD AMOUNT ANALYSIS BY TIME PERIOD
# =====================================================

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 1. Project directory
project_dir = Path(__file__).resolve().parents[1]

# 2. Create reports folder
reports_dir = project_dir / "reports"
reports_dir.mkdir(parents=True, exist_ok=True)

# 3. Load dataset
df = pd.read_csv(project_dir / "dataset" / "creditcard.csv")

# 4. Convert seconds into elapsed hours
df["Hour"] = (df["Time"] // 3600).astype(int)

# 5. Group transactions by hour and class
hourly_data = df.groupby(
    ["Hour", "Class"]
).agg(
    transaction_count=("Amount", "count"),
    average_amount=("Amount", "mean")
).reset_index()

print("\nHOURLY TRANSACTION ANALYSIS")
print(hourly_data.head(10))

# 6. Calculate hourly fraud counts
fraud_hourly = (
    df[df["Class"] == 1]
    .groupby("Hour")
    .size()
)

print("\nFRAUD TRANSACTIONS BY HOUR")
print(fraud_hourly)

# 7. Plot fraudulent transaction counts
plt.figure(figsize=(12, 5))

plt.bar(
    fraud_hourly.index,
    fraud_hourly.values
)

plt.title("Fraudulent Transactions by Elapsed Hour")
plt.xlabel("Elapsed Hour")
plt.ylabel("Number of Fraudulent Transactions")
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

# 8. Save graph
output_path = reports_dir / "05_fraud_amount_time_analysis.png"

plt.savefig(output_path, dpi=300, bbox_inches="tight")

print("\nGRAPH SAVED:", output_path)

# 9. Display graph
plt.show()

print("\nDAY 5 ANALYSIS COMPLETED!")
