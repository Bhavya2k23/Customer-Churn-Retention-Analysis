import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = PROJECT_DIR / "data" / "raw"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


# 1. Load datasets
print("\n========== LOADING DATA ==========")

customers = pd.read_csv(RAW_DIR / "customer_data.csv")
transactions = pd.read_csv(RAW_DIR / "transactions_data.csv")

print("Customer Records:", len(customers))
print("Transaction Records:", len(transactions))


# 2. Convert date columns
print("\n========== DATE CONVERSION ==========")

customer_date_columns = [
    "first_tx",
    "last_tx",
    "last_survey_date",
    "last_transaction_date",
    "first_transaction_date"
]

for column in customer_date_columns:
    if column in customers.columns:
        customers[column] = pd.to_datetime(
            customers[column], errors="coerce"
        )

transactions["date"] = pd.to_datetime(
    transactions["date"], errors="coerce"
)

print("Customer date columns converted.")
print("Transaction date column converted.")


# 3. Remove exact duplicate transactions
print("\n========== DUPLICATE REMOVAL ==========")

duplicate_count = transactions.duplicated().sum()

transactions = transactions.drop_duplicates()

print("Duplicate Rows Removed:", duplicate_count)
print("Remaining Transactions:", len(transactions))


# 4. Handle missing categorical values
print("\n========== MISSING VALUE HANDLING ==========")

if "feature_requests" in customers.columns:
    customers["feature_requests"] = (
        customers["feature_requests"]
        .fillna("No recorded request")
    )

if "complaint_topics" in customers.columns:
    customers["complaint_topics"] = (
        customers["complaint_topics"]
        .fillna("No recorded complaint")
    )

print("Feature requests and complaint topics handled.")
print("Credit utilization missing values preserved.")


# 5. Save cleaned datasets
print("\n========== SAVING CLEANED DATA ==========")

customers.to_csv(
    PROCESSED_DIR / "customers_cleaned.csv",
    index=False
)

transactions.to_csv(
    PROCESSED_DIR / "transactions_cleaned.csv",
    index=False
)

print("customers_cleaned.csv saved.")
print("transactions_cleaned.csv saved.")


# 6. Final data quality summary
print("\n========== FINAL DATA QUALITY ==========")

print("Customer Dataset Shape:", customers.shape)
print("Transaction Dataset Shape:", transactions.shape)

print("\nRemaining Customer Missing Values:")
print(customers.isnull().sum()[customers.isnull().sum() > 0])

print("\nRemaining Transaction Missing Values:")
print(transactions.isnull().sum()[transactions.isnull().sum() > 0])

print("\nDuplicate Customer Rows:", customers.duplicated().sum())
print("Duplicate Transaction Rows:", transactions.duplicated().sum())

print("\n========== DATA CLEANING COMPLETED ==========")