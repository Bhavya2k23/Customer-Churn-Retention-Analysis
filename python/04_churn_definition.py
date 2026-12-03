import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

# Load cleaned datasets
customers = pd.read_csv(
    PROCESSED_DIR / "customers_cleaned.csv"
)

transactions = pd.read_csv(
    PROCESSED_DIR / "transactions_cleaned.csv"
)

# Convert date columns
customers["last_tx"] = pd.to_datetime(
    customers["last_tx"], errors="coerce"
)

transactions["date"] = pd.to_datetime(
    transactions["date"], errors="coerce"
)

# Observation end date
observation_date = transactions["date"].max()

print("\n========== CHURN DEFINITION ==========")

print("Observation End Date:", observation_date.date())

# Calculate days since last transaction
customers["days_inactive"] = (
    observation_date - customers["last_tx"]
).dt.days

# Check invalid or missing dates
print("Missing Last Transaction Dates:",
      customers["last_tx"].isna().sum())

print("Negative Inactivity Values:",
      (customers["days_inactive"] < 0).sum())

# Classify customers
def classify_inactivity(days):

    if pd.isna(days):
        return "Unknown"

    elif days >= 90:
        return "90+ Days Inactive"

    elif days >= 60:
        return "60-89 Days Inactive"

    elif days >= 30:
        return "30-59 Days Inactive"

    else:
        return "Recently Active"


customers["inactivity_status"] = (
    customers["days_inactive"].apply(classify_inactivity)
)

# Create inactivity flags
customers["inactive_30_days"] = (
    customers["days_inactive"] >= 30
).fillna(False).astype(int)

customers["inactive_60_days"] = (
    customers["days_inactive"] >= 60
).fillna(False).astype(int)

customers["inactive_90_days"] = (
    customers["days_inactive"] >= 90
).fillna(False).astype(int)


# Inactivity summary
print("\n========== CUSTOMER INACTIVITY SUMMARY ==========")

inactivity_summary = (
    customers["inactivity_status"]
    .value_counts()
    .reindex(
        [
            "Recently Active",
            "30-59 Days Inactive",
            "60-89 Days Inactive",
            "90+ Days Inactive",
            "Unknown"
        ],
        fill_value=0
    )
)

print(inactivity_summary)

# Threshold summary
print("\n========== INACTIVITY THRESHOLD SUMMARY ==========")

print("Inactive for 30+ Days:",
      customers["inactive_30_days"].sum())

print("Inactive for 60+ Days:",
      customers["inactive_60_days"].sum())

print("Inactive for 90+ Days:",
      customers["inactive_90_days"].sum())

# Inactivity percentages
total_customers = len(customers)

print("\n========== INACTIVITY PERCENTAGES ==========")

for label, count in [
    ("30+ Days", customers["inactive_30_days"].sum()),
    ("60+ Days", customers["inactive_60_days"].sum()),
    ("90+ Days", customers["inactive_90_days"].sum())
]:

    percentage = (count / total_customers) * 100

    print(f"{label}: {percentage:.2f}%")

# Save churn analysis
output_columns = [
    "customer_id",
    "last_tx",
    "days_inactive",
    "inactivity_status",
    "inactive_30_days",
    "inactive_60_days",
    "inactive_90_days"
]

churn_analysis = customers[output_columns].copy()

churn_analysis.to_csv(
    PROCESSED_DIR / "churn_analysis.csv",
    index=False
)

print("\nSaved: churn_analysis.csv")

print("\n========== CHURN ANALYSIS COMPLETED ==========")