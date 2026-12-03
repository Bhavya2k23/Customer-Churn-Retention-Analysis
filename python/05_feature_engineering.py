import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

# Load datasets
customers = pd.read_csv(
    PROCESSED_DIR / "customers_cleaned.csv"
)

transactions = pd.read_csv(
    PROCESSED_DIR / "transactions_cleaned.csv"
)

churn = pd.read_csv(
    PROCESSED_DIR / "churn_analysis.csv"
)

# Convert transaction date
transactions["date"] = pd.to_datetime(transactions["date"])

# Observation date
observation_date = transactions["date"].max()

print("\n========== FEATURE ENGINEERING ==========")

# 1. Transaction summary
transaction_summary = transactions.groupby("customer_id").agg(
    total_transactions=("amount", "count"),
    total_transaction_amount=("amount", "sum"),
    average_transaction_amount=("amount", "mean"),
    active_months=("date", lambda x: x.dt.to_period("M").nunique())
).reset_index()


# 2. Transaction type counts
transaction_types = transactions.pivot_table(
    index="customer_id",
    columns="type",
    values="amount",
    aggfunc="count",
    fill_value=0
).reset_index()

transaction_types.columns.name = None

transaction_types = transaction_types.rename(columns={
    "Transfer": "transfer_count",
    "Payment": "payment_count",
    "Withdrawal": "withdrawal_count",
    "Deposit": "deposit_count"
})


# 3. Recent 90-day and previous 90-day activity
recent_start = observation_date - pd.Timedelta(days=89)
previous_start = observation_date - pd.Timedelta(days=179)
previous_end = observation_date - pd.Timedelta(days=90)

recent_transactions = transactions[
    transactions["date"] >= recent_start
]

previous_transactions = transactions[
    (transactions["date"] >= previous_start) &
    (transactions["date"] <= previous_end)
]

recent_summary = recent_transactions.groupby("customer_id").size()

previous_summary = previous_transactions.groupby("customer_id").size()

transaction_summary["recent_90d_transactions"] = (
    transaction_summary["customer_id"]
    .map(recent_summary)
    .fillna(0)
    .astype(int)
)

transaction_summary["previous_90d_transactions"] = (
    transaction_summary["customer_id"]
    .map(previous_summary)
    .fillna(0)
    .astype(int)
)


# 4. Calculate transaction change percentage
previous = transaction_summary["previous_90d_transactions"].astype(float)
recent = transaction_summary["recent_90d_transactions"].astype(float)

previous = previous.replace(0, float("nan"))

transaction_summary["transaction_change_pct"] = (
    (recent - transaction_summary["previous_90d_transactions"]) 
    / previous * 100
)

# 5. Combine customer information
customer_features = customers.merge(
    churn,
    on="customer_id",
    how="left",
    suffixes=("", "_churn")
)

customer_features = customer_features.merge(
    transaction_summary,
    on="customer_id",
    how="left"
)

customer_features = customer_features.merge(
    transaction_types,
    on="customer_id",
    how="left"
)

# Fill missing transaction type counts
type_columns = [
    "transfer_count",
    "payment_count",
    "withdrawal_count",
    "deposit_count"
]

for column in type_columns:
    if column in customer_features.columns:
        customer_features[column] = (
            customer_features[column].fillna(0).astype(int)
        )

# Round numerical values
customer_features["average_transaction_amount"] = (
    customer_features["average_transaction_amount"].round(2)
)

customer_features["transaction_change_pct"] = (
    customer_features["transaction_change_pct"].round(2)
)

# 6. Save customer features
output_file = PROCESSED_DIR / "customer_features.csv"

customer_features.to_csv(output_file, index=False)

# 7. Final summary
print("\nCustomer Features Shape:", customer_features.shape)

print("\nNew Features:")
print([
    "total_transactions",
    "total_transaction_amount",
    "average_transaction_amount",
    "active_months",
    "transfer_count",
    "payment_count",
    "withdrawal_count",
    "deposit_count",
    "recent_90d_transactions",
    "previous_90d_transactions",
    "transaction_change_pct"
])

print("\nSaved:", output_file)

# 8. Validate engineered features
print("\n========== FEATURE VALIDATION ==========")

# Check customer records
print(
    "Unique Customer IDs:",
    customer_features["customer_id"].nunique()
)

print(
    "Duplicate Customer IDs:",
    customer_features["customer_id"].duplicated().sum()
)

# Check transaction count
print(
    "Total Transactions:",
    customer_features["total_transactions"].sum()
)

print(
    "Transaction Type Count:",
    customer_features[
        type_columns
    ].sum().sum()
)

# Check transaction amount
print(
    "Total Transaction Amount:",
    customer_features["total_transaction_amount"].sum()
)

# Check active months
print(
    "Minimum Active Months:",
    customer_features["active_months"].min()
)

print(
    "Maximum Active Months:",
    customer_features["active_months"].max()
)

# Check transaction change percentage
print(
    "Missing Transaction Change:",
    customer_features["transaction_change_pct"].isna().sum()
)

print(
    "Infinite Transaction Change:",
    customer_features["transaction_change_pct"].isin(
        [float("inf"), float("-inf")]
    ).sum()
)

print("\nFeature validation completed.")

print("\n========== FEATURE ENGINEERING COMPLETED ==========")