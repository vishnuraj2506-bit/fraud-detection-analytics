
# =====================================================
# DAY 6: FRAUD RATE ANALYSIS BY HOUR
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

# 4. Calculate elapsed hour
df["Hour"] = (df["Time"] // 3600).astype(int)

# 5. Calculate total transactions per hour
total_transactions = df.groupby("Hour").size()

# 6. Calculate fraud transactions per hour
fraud_transactions = (
    df[df["Class"] == 1]
    .groupby("Hour")
    .size()
)

# 7. Calculate fraud rate
fraud_rate = (
    fraud_transactions / total_transactions
) * 100

print("\nFRAUD RATE BY ELAPSED HOUR")
print(fraud_rate.round(3))

# 8. Create graph
plt.figure(figsize=(12, 5))

plt.plot(
    fraud_rate.index,
    fraud_rate.values,
    marker="o"
)

plt.title("Fraud Rate by Elapsed Hour")
plt.xlabel("Elapsed Hour")
plt.ylabel("Fraud Rate (%)")
plt.grid(alpha=0.3)

plt.tight_layout()

# 9. Save graph
output_path = reports_dir / "06_fraud_rate_analysis.png"

plt.savefig(output_path, dpi=300, bbox_inches="tight")

print("\nGRAPH SAVED:", output_path)

# 10. Display graph
plt.show()

print("\nDAY 6 ANALYSIS COMPLETED!")
