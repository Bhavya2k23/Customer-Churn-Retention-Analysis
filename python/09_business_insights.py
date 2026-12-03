import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

# Load datasets
customers = pd.read_csv(
    PROCESSED_DIR / "customer_features.csv"
)

segmentation = pd.read_csv(
    PROCESSED_DIR / "customer_segmentation.csv"
)

risk = pd.read_csv(
    PROCESSED_DIR / "customer_risk_scores.csv"
)

print("\n========== BUSINESS INSIGHTS ==========")

# 1. Customer overview
print("\n1. CUSTOMER OVERVIEW")

print("Total Customers:", len(customers))

print(
    "Total Transactions:",
    customers["total_transactions"].sum()
)

print(
    "Total Transaction Amount:",
    customers["total_transaction_amount"].sum()
)


# 2. Customer inactivity
print("\n2. CUSTOMER INACTIVITY")

print(
    "30+ Days Inactive:",
    (customers["days_inactive"] >= 30).sum()
)

print(
    "60+ Days Inactive:",
    (customers["days_inactive"] >= 60).sum()
)

print(
    "90+ Days Inactive:",
    (customers["days_inactive"] >= 90).sum()
)


# 3. Product adoption
print("\n3. PRODUCT ADOPTION")

products = [
    "savings_account",
    "credit_card",
    "personal_loan",
    "investment_account",
    "insurance_product"
]

for product in products:

    count = customers[product].sum()

    percentage = count / len(customers) * 100

    print(f"{product}: {count} ({percentage:.2f}%)")


# 4. Customer retention priority
print("\n4. RETENTION PRIORITY")

print(
    segmentation["retention_priority"].value_counts()
)


# 5. Customer risk distribution
print("\n5. CUSTOMER RISK DISTRIBUTION")

print(
    risk["risk_level"].value_counts()
)

high_risk_count = risk[
    risk["risk_level"].isin(["Critical", "High"])
].shape[0]

print("High and Critical Risk Customers:", high_risk_count)


# 6. Risk by CLV
print("\n6. RISK BY CUSTOMER VALUE")

print(
    pd.crosstab(
        risk["clv_segment"],
        risk["risk_level"]
    )
)


# 7. Retention recommendations
print("\n7. BUSINESS RECOMMENDATIONS")

print("1. Prioritise Critical-risk customers.")
print("2. Launch re-engagement campaigns for High-risk customers.")
print("3. Monitor customers with declining transaction activity.")
print("4. Develop retention strategies for valuable customers.")
print("5. Monitor customer inactivity regularly.")


print("\n========== BUSINESS ANALYSIS COMPLETED ==========")