import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_DIR / "data" / "raw"

CUSTOMER_FILE = RAW_DIR / "customer_data.csv"
TRANSACTION_FILE = RAW_DIR / "transactions_data.csv"


# Check whether files exist
if not CUSTOMER_FILE.exists() or not TRANSACTION_FILE.exists():
    raise FileNotFoundError(
        "Dataset files not found. Please check the data/raw folder."
    )


# Load datasets
print("\n========== LOADING DATA ==========")

customers = pd.read_csv(CUSTOMER_FILE)
transactions = pd.read_csv(TRANSACTION_FILE)

print("Customer Dataset Shape:", customers.shape)
print("Transaction Dataset Shape:", transactions.shape)


# 1. Column names
print("\n========== COLUMN NAMES ==========")

print("\nCustomer Columns:")
print(customers.columns.tolist())

print("\nTransaction Columns:")
print(transactions.columns.tolist())


# 2. Data types
print("\n========== DATA TYPES ==========")

print("\nCustomer Data Types:")
print(customers.dtypes)

print("\nTransaction Data Types:")
print(transactions.dtypes)


# 3. Missing values
print("\n========== MISSING VALUES ==========")

print("\nCustomer Missing Values:")
customer_missing = customers.isnull().sum()
print(customer_missing[customer_missing > 0])

print("\nTransaction Missing Values:")
transaction_missing = transactions.isnull().sum()
print(transaction_missing[transaction_missing > 0])


# 4. Duplicate records
print("\n========== DUPLICATE RECORDS ==========")

print("Duplicate Customer Rows:", customers.duplicated().sum())
print("Duplicate Transaction Rows:", transactions.duplicated().sum())

if "customer_id" in customers.columns:
    print(
        "Duplicate Customer IDs:",
        customers["customer_id"].duplicated().sum()
    )


# 5. Unique customers
print("\n========== CUSTOMER SUMMARY ==========")

if "customer_id" in customers.columns:
    print("Total Customer Rows:", len(customers))
    print("Unique Customers:", customers["customer_id"].nunique())


# 6. Transaction date analysis
print("\n========== TRANSACTION DATE ANALYSIS ==========")

if "date" in transactions.columns:
    transactions["date"] = pd.to_datetime(
        transactions["date"], errors="coerce"
    )

    print("Earliest Transaction:", transactions["date"].min())
    print("Latest Transaction:", transactions["date"].max())
    print("Invalid Transaction Dates:", transactions["date"].isna().sum())


# 7. Transaction type analysis
print("\n========== TRANSACTION TYPE ANALYSIS ==========")

if "type" in transactions.columns:
    print(transactions["type"].value_counts(dropna=False))


# 8. Numerical summary
print("\n========== NUMERICAL SUMMARY ==========")

print("\nCustomer Numerical Summary:")
print(customers.select_dtypes(include="number").describe().round(2))

print("\nTransaction Numerical Summary:")
print(transactions.select_dtypes(include="number").describe().round(2))


# 9. Customer ID validation
print("\n========== CUSTOMER ID VALIDATION ==========")

if "customer_id" in customers.columns and "customer_id" in transactions.columns:

    customer_ids = set(customers["customer_id"].dropna().unique())
    transaction_ids = set(transactions["customer_id"].dropna().unique())

    unmatched_ids = transaction_ids - customer_ids

    print("Unique Customers in Customer Dataset:", len(customer_ids))
    print("Unique Customers in Transaction Dataset:", len(transaction_ids))
    print("Unmatched Transaction Customer IDs:", len(unmatched_ids))


# 10. Transaction amount validation
print("\n========== TRANSACTION AMOUNT VALIDATION ==========")

if "amount" in transactions.columns:
    print("Zero Amount Transactions:", (transactions["amount"] == 0).sum())
    print("Negative Amount Transactions:", (transactions["amount"] < 0).sum())


# 11. Final summary
print("\n========== DATA AUDIT COMPLETED ==========")
print("Customer Dataset:", customers.shape)
print("Transaction Dataset:", transactions.shape)
print("No records have been modified or deleted.")
