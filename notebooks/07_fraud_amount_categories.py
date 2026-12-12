
# =====================================================
# DAY 7: FRAUD AMOUNT CATEGORY ANALYSIS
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

# 4. Create transaction amount categories
bins = [-0.01, 50, 100, 500, 1000, float("inf")]

labels = [
    "0-50",
    "50-100",
    "100-500",
    "500-1000",
    "1000+"
]

df["Amount_Category"] = pd.cut(
    df["Amount"],
    bins=bins,
    labels=labels
)

# 5. Count fraud and legitimate transactions
category_analysis = pd.crosstab(
    df["Amount_Category"],
    df["Class"]
)

category_analysis.columns = [
    "Legitimate",
    "Fraudulent"
]

print("\nTRANSACTION AMOUNT CATEGORY ANALYSIS")
print(category_analysis)

# 6. Calculate fraud rate by category
fraud_rate = (
    category_analysis["Fraudulent"] /
    category_analysis.sum(axis=1)
) * 100

print("\nFRAUD RATE BY AMOUNT CATEGORY (%)")
print(fraud_rate.round(3))

# 7. Create visualization
plt.figure(figsize=(11, 6))

fraud_rate.plot(
    kind="bar",
    edgecolor="black"
)

plt.title("Fraud Rate by Transaction Amount Category")
plt.xlabel("Transaction Amount Category")
plt.ylabel("Fraud Rate (%)")
plt.xticks(rotation=0)
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

# 8. Save graph
output_path = reports_dir / "07_fraud_amount_categories.png"

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nGRAPH SAVED:", output_path)

# 9. Display graph
plt.show()

print("\nDAY 7 ANALYSIS COMPLETED!")
