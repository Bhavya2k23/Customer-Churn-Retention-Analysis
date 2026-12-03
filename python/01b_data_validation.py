import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_DIR / "data" / "raw"

# Load datasets
customers = pd.read_csv(RAW_DIR / "customer_data.csv")
transactions = pd.read_csv(RAW_DIR / "transactions_data.csv")

transactions["date"] = pd.to_datetime(
    transactions["date"], errors="coerce"
)

print("\n========== 1. DUPLICATE TRANSACTIONS ==========")

duplicates = transactions[
    transactions.duplicated(keep=False)
]

print("Duplicate Transaction Rows:", len(duplicates))

print("\nSample Duplicate Records:")
print(duplicates.head(10))


print("\n========== 2. CUSTOMER DATE VALIDATION ==========")

for column in ["last_tx", "last_transaction_date"]:
    if column in customers.columns:

        customers[column] = pd.to_datetime(
            customers[column], errors="coerce"
        )

        actual_dates = transactions.groupby("customer_id")["date"].max()

        comparison = customers[
            ["customer_id", column]
        ].copy()

        comparison["actual_last_transaction"] = (
            comparison["customer_id"].map(actual_dates)
        )

        comparison["date_match"] = (
            comparison[column]
            == comparison["actual_last_transaction"]
        )

        print(f"\nColumn: {column}")
        print("Matching Customers:", comparison["date_match"].sum())
        print("Mismatching Customers:", (~comparison["date_match"]).sum())

        print("\nSample Mismatches:")
        print(
            comparison[
                comparison["date_match"] == False
            ].head(10)
        )


print("\n========== 3. TRANSACTION TOTAL VALIDATION ==========")

transaction_summary = transactions.groupby("customer_id").agg(
    actual_tx_count=("amount", "count"),
    actual_avg_amount=("amount", "mean"),
    actual_total_amount=("amount", "sum")
).reset_index()

comparison = customers.merge(
    transaction_summary,
    on="customer_id",
    how="left"
)

checks = {
    "tx_count": "actual_tx_count",
    "avg_tx_value": "actual_avg_amount",
    "total_tx_volume": "actual_total_amount"
}

for customer_column, actual_column in checks.items():

    if customer_column in comparison.columns:

        match = (
            comparison[customer_column].round(2)
            == comparison[actual_column].round(2)
        )

        print(f"\nComparing {customer_column}")
        print("Matching Customers:", match.sum())
        print("Mismatching Customers:", (~match).sum())


print("\n========== 4. MISSING VALUE INVESTIGATION ==========")

for column in ["feature_requests", "complaint_topics"]:

    if column in customers.columns:

        print(f"\nColumn: {column}")
        print(customers[column].value_counts(dropna=False).head(15))


print("\n========== VALIDATION COMPLETED ==========")
print("Original datasets have not been modified.")