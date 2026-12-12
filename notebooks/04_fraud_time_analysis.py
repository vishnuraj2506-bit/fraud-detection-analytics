
# =====================================================
# FRAUD DETECTION ANALYTICS
# DAY 4: FRAUD PATTERNS OVER TIME
# =====================================================

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# STEP 1: PROJECT DIRECTORY
project_dir = Path(__file__).resolve().parents[1]

# STEP 2: CREATE REPORTS FOLDER
reports_dir = project_dir / "reports"
reports_dir.mkdir(parents=True, exist_ok=True)

# STEP 3: LOAD DATASET
file_path = project_dir / "dataset" / "creditcard.csv"

df = pd.read_csv(file_path)

print("\nDATASET LOADED SUCCESSFULLY")
print("Total transactions:", len(df))

# STEP 4: SEPARATE TRANSACTIONS
legitimate = df[df["Class"] == 0]
fraudulent = df[df["Class"] == 1]

print("\nTRANSACTION COUNTS")
print("Legitimate transactions:", len(legitimate))
print("Fraudulent transactions:", len(fraudulent))

# STEP 5: AVERAGE TRANSACTION TIME
print("\nAVERAGE TRANSACTION TIME")

print("Legitimate:",
      legitimate["Time"].mean())

print("Fraudulent:",
      fraudulent["Time"].mean())

# STEP 6: FRAUD PERCENTAGE
fraud_percentage = (
    len(fraudulent) / len(df)
) * 100

print("\nFRAUD TRANSACTION PERCENTAGE")
print(round(fraud_percentage, 3), "%")

# STEP 7: CREATE TIME DISTRIBUTION GRAPH
plt.figure(figsize=(12, 6))

plt.hist(
    legitimate["Time"],
    bins=48,
    alpha=0.6,
    label="Legitimate",
    density=True
)

plt.hist(
    fraudulent["Time"],
    bins=48,
    alpha=0.6,
    label="Fraudulent",
    density=True
)

plt.title("Fraud vs Legitimate Transactions Over Time")
plt.xlabel("Time (seconds from dataset start)")
plt.ylabel("Density")

plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

# STEP 8: SAVE GRAPH
output_path = reports_dir / "04_fraud_time_analysis.png"

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

print("\nGRAPH SAVED SUCCESSFULLY!")
print("Saved location:", output_path)

# STEP 9: DISPLAY GRAPH
plt.show()

print("\nDAY 4 ANALYSIS COMPLETED!")
