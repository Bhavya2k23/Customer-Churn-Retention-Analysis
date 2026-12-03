import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

# Load cleaned transactions
transactions = pd.read_csv(
    PROCESSED_DIR / "transactions_cleaned.csv"
)

transactions["date"] = pd.to_datetime(transactions["date"])

print("\n========== MONTHLY ACTIVITY ANALYSIS ==========")

# Create month column
transactions["month"] = transactions["date"].dt.to_period("M")

# Monthly activity summary
monthly_activity = transactions.groupby("month").agg(
    total_transactions=("customer_id", "count"),
    unique_customers=("customer_id", "nunique"),
    total_transaction_amount=("amount", "sum"),
    average_transaction_amount=("amount", "mean")
).reset_index()

# Convert month to string for CSV
monthly_activity["month"] = monthly_activity["month"].astype(str)

# Round average amount
monthly_activity["average_transaction_amount"] = (
    monthly_activity["average_transaction_amount"].round(2)
)

# Display results
print("\nMonthly Transaction Summary:")
print(monthly_activity.to_string(index=False))


# Highest and lowest activity months
highest_month = monthly_activity.loc[
    monthly_activity["total_transactions"].idxmax()
]

lowest_month = monthly_activity.loc[
    monthly_activity["total_transactions"].idxmin()
]

print("\n========== KEY FINDINGS ==========")

print(
    "Highest Activity Month:",
    highest_month["month"],
    "| Transactions:",
    highest_month["total_transactions"]
)

print(
    "Lowest Activity Month:",
    lowest_month["month"],
    "| Transactions:",
    lowest_month["total_transactions"]
)


# Save monthly activity
output_file = PROCESSED_DIR / "monthly_activity.csv"

monthly_activity.to_csv(output_file, index=False)

print("\nMonthly activity saved to:", output_file)

print("\n========== ANALYSIS COMPLETED ==========")