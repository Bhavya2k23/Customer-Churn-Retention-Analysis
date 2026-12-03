import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

# Load customer features
df = pd.read_csv(
    PROCESSED_DIR / "customer_features.csv"
)

print("\n========== EXPLORATORY DATA ANALYSIS ==========")

print("\nDataset Shape:", df.shape)


# 1. Customer Demographics
print("\n========== CUSTOMER DEMOGRAPHICS ==========")

print("\nGender Distribution:")
print(df["gender"].value_counts())

print("\nIncome Distribution:")
print(df["income_bracket"].value_counts())

print("\nCustomer Segment Distribution:")
print(df["customer_segment"].value_counts())


# 2. Product Analysis
print("\n========== PRODUCT ANALYSIS ==========")

product_columns = [
    "savings_account",
    "credit_card",
    "personal_loan",
    "investment_account",
    "insurance_product"
]

for column in product_columns:

    if column in df.columns:

        count = df[column].sum()

        percentage = (count / len(df)) * 100

        print(
            f"{column}: {count} customers ({percentage:.2f}%)"
        )


# 3. Transaction Analysis
print("\n========== TRANSACTION ANALYSIS ==========")

print(
    "Total Transactions:",
    df["total_transactions"].sum()
)

print(
    "Total Transaction Amount:",
    df["total_transaction_amount"].sum()
)

print(
    "Average Transaction Amount:",
    df["average_transaction_amount"].mean().round(2)
)

print(
    "Average Transactions per Customer:",
    df["total_transactions"].mean().round(2)
)


# 4. Customer Inactivity Analysis
print("\n========== CUSTOMER INACTIVITY ==========")

print(
    df["inactivity_status"].value_counts()
)

print("\nInactivity by Customer Segment:")

print(
    pd.crosstab(
        df["customer_segment"],
        df["inactivity_status"]
    )
)


# 5. Customer Value Analysis
print("\n========== CUSTOMER VALUE ANALYSIS ==========")

print("\nCustomer Lifetime Value Summary:")

print(
    df["customer_lifetime_value"].describe().round(2)
)

# High-value inactive customers
high_value_inactive = df[
    (df["clv_segment"].str.lower() == "high") &
    (df["inactive_30_days"] == 1)
]

print(
    "\nHigh-Value Customers Inactive for 30+ Days:",
    len(high_value_inactive)
)


# 6. Transaction Behaviour Analysis
print("\n========== TRANSACTION BEHAVIOUR ==========")

print("\nAverage Recent 90-Day Transactions:")
print(df["recent_90d_transactions"].mean().round(2))

print("\nAverage Previous 90-Day Transactions:")
print(df["previous_90d_transactions"].mean().round(2))

print("\nTransaction Change Summary:")
print(df["transaction_change_pct"].describe().round(2))


# 7. Customer Satisfaction
print("\n========== CUSTOMER SATISFACTION ==========")

print(
    df["satisfaction_score"].describe().round(2)
)

print("\nSatisfaction by Inactivity Status:")

print(
    df.groupby("inactivity_status")[
        "satisfaction_score"
    ].mean().round(2)
)


# 8. Final Summary
print("\n========== EDA COMPLETED ==========")

print("Total Customers:", len(df))

print(
    "Customers Inactive for 30+ Days:",
    df["inactive_30_days"].sum()
)

print(
    "Customers Inactive for 90+ Days:",
    df["inactive_90_days"].sum()
)

# 9. Additional EDA Validation

print("\n========== ADDITIONAL EDA VALIDATION ==========")

# CLV segment distribution
print("\nCLV Segment Distribution:")
print(df["clv_segment"].value_counts(dropna=False))

# High-value inactive customer investigation
print("\nInactive Customers by CLV Segment:")

print(
    pd.crosstab(
        df["clv_segment"],
        df["inactivity_status"]
    )
)

# Inactivity percentage by customer segment
print("\nInactivity Percentage by Customer Segment:")

segment_inactivity = pd.crosstab(
    df["customer_segment"],
    df["inactivity_status"],
    normalize="index"
) * 100

print(segment_inactivity.round(2))

# Customer satisfaction score distribution
print("\nSatisfaction Score Distribution:")

print(df["satisfaction_score"].value_counts().sort_index())

# CLV summary by inactivity
print("\nAverage Customer Lifetime Value by Inactivity:")

print(
    df.groupby("inactivity_status")[
        "customer_lifetime_value"
    ].mean().round(2)
)