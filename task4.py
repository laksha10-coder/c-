import pandas as pd

# Load your dataset
data = pd.read_csv("Task 3 and 4_Loan_Data (1).csv")

# -----------------------------
# FIND FICO COLUMN AUTOMATICALLY
# -----------------------------
fico_col = None
for col in data.columns:
    if "fico" in col.lower():
        fico_col = col
        break

if fico_col is None:
    raise ValueError("FICO column not found")

print("Using column:", fico_col)

# -----------------------------
# CREATE BUCKETS (QUANTILE BASED)
# -----------------------------
data['fico_bucket'] = pd.qcut(
    data[fico_col],
    q=5,
    labels=["Very Low", "Low", "Medium", "High", "Very High"]
)

# Show result
print(data[[fico_col, 'fico_bucket']].head())