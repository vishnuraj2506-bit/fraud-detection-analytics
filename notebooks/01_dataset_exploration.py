
import pandas as pd
from pathlib import Path

# Find the project directory
project_dir = Path(__file__).resolve().parents[1]

# Load the dataset
file_path = project_dir / "dataset" / "creditcard.csv"
df = pd.read_csv(file_path)

# Display first 5 transactions
print("\nFIRST 5 TRANSACTIONS")
print(df.head())

# Display dataset dimensions
print("\nDATASET SHAPE")
print(df.shape)

# Display column information
print("\nDATASET INFORMATION")
df.info()

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Count legitimate and fraudulent transactions
print("\nTRANSACTION CLASSIFICATION")
print(df["Class"].value_counts())


# 1. Count each transaction type
print("\n--- FRAUD vs LEGITIMATE TRANSACTIONS ---")

class_counts = df["Class"].value_counts()

print("Legitimate transactions:", class_counts[0])
print("Fraudulent transactions:", class_counts[1])


# 2. Calculate percentages
print("\n--- TRANSACTION PERCENTAGES ---")

class_percentage = df["Class"].value_counts(normalize=True) * 100

print(class_percentage)


# 3. Analyse transaction amounts
print("\n--- TRANSACTION AMOUNT ANALYSIS ---")

print(df["Amount"].describe())


# 4. Compare amounts by transaction type
print("\n--- AVERAGE AMOUNT BY CLASS ---")

print(df.groupby("Class")["Amount"].mean())


# 5. Check duplicate transactions
print("\n--- DUPLICATE RECORDS ---")

print("Duplicate rows:", df.duplicated().sum())


import matplotlib.pyplot as plt

# Count legitimate and fraudulent transactions
class_counts = df["Class"].value_counts().sort_index()

# Create bar chart
plt.figure(figsize=(8, 5))

plt.bar(
    ["Legitimate", "Fraudulent"],
    class_counts.values
)

plt.title("Fraud vs Legitimate Transactions")
plt.xlabel("Transaction Type")
plt.ylabel("Number of Transactions")

# Display transaction counts
for index, value in enumerate(class_counts.values):
    plt.text(index, value, str(value), ha="center")

plt.tight_layout()
plt.show()
