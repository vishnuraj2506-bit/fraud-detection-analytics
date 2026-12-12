
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load dataset
project_dir = Path(__file__).resolve().parents[1]
df = pd.read_csv(project_dir / "dataset" / "creditcard.csv")

# Separate transaction classes
legitimate = df[df["Class"] == 0]
fraudulent = df[df["Class"] == 1]

# Create histograms
plt.figure(figsize=(10, 5))

plt.hist(
    legitimate["Amount"],
    bins=50,
    alpha=0.6,
    label="Legitimate",
    density=True
)

plt.hist(
    fraudulent["Amount"],
    bins=50,
    alpha=0.6,
    label="Fraudulent",
    density=True
)

plt.title("Transaction Amount Distribution")
plt.xlabel("Transaction Amount")
plt.ylabel("Density")
plt.legend()

plt.tight_layout()
plt.show()

plt.tight_layout()

# Save graph automatically
plt.savefig(
    project_dir / "reports" / "03_amount_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

# Display graph
plt.show()

plt.title("Transaction Amount Distribution")
plt.xlabel("Transaction Amount")
plt.ylabel("Density")
plt.legend()
plt.tight_layout()

# Save graph
output_path = project_dir / "reports" / "03_amount_distribution.png"
plt.savefig(output_path, dpi=300, bbox_inches="tight")

print("Graph saved successfully at:", output_path)

# Display graph
plt.show()