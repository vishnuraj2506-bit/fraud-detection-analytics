
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load dataset
project_dir = Path(__file__).resolve().parents[1]
df = pd.read_csv(project_dir / "dataset" / "creditcard.csv")

# Compare transaction amounts
print("\nAVERAGE TRANSACTION AMOUNT")

print(
    df.groupby("Class")["Amount"].mean()
)

# Statistical summary
print("\nTRANSACTION AMOUNT SUMMARY")

print(
    df.groupby("Class")["Amount"].describe()
)

# Create boxplot
plt.figure(figsize=(9, 5))

df.boxplot(
    column="Amount",
    by="Class"
)

plt.title("Transaction Amount by Class")
plt.suptitle("")
plt.xlabel("Transaction Class (0 = Legitimate, 1 = Fraud)")
plt.ylabel("Transaction Amount")
plt.tight_layout()
plt.show()
