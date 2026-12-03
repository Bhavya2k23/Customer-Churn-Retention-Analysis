import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

# Load customer features
df = pd.read_csv(
    PROCESSED_DIR / "customer_features.csv"
)

print("\n========== CUSTOMER RISK SCORING ==========")


# 1. Calculate inactivity score
def inactivity_score(days):

    if pd.isna(days):
        return 0

    elif days >= 90:
        return 30

    elif days >= 60:
        return 20

    elif days >= 30:
        return 10

    return 0


df["inactivity_score"] = (
    df["days_inactive"].apply(inactivity_score)
)


# 2. Calculate customer value score
def customer_value_score(segment):

    segment = str(segment).strip().lower()

    if segment == "platinum":
        return 20

    elif segment == "gold":
        return 10

    return 0


df["value_score"] = (
    df["clv_segment"].apply(customer_value_score)
)


# 3. Calculate transaction behaviour score
def transaction_score(row):

    previous = row["previous_90d_transactions"]
    recent = row["recent_90d_transactions"]

    # No transactions in either period
    if previous == 0 and recent == 0:
        return 20

    change = row["transaction_change_pct"]

    if pd.isna(change):
        return 0

    elif change < -30:
        return 20

    elif change < 0:
        return 10

    return 0


df["transaction_score"] = df.apply(
    transaction_score,
    axis=1
)


# 4. Calculate total risk score
df["risk_score"] = (
    df["inactivity_score"]
    + df["value_score"]
    + df["transaction_score"]
)


# 5. Assign risk category
def assign_risk(score):

    if score >= 60:
        return "Critical"

    elif score >= 40:
        return "High"

    elif score >= 20:
        return "Medium"

    return "Low"


df["risk_level"] = df["risk_score"].apply(assign_risk)


# 6. Risk summary
print("\n========== RISK LEVEL SUMMARY ==========")

risk_summary = (
    df["risk_level"]
    .value_counts()
    .reindex(
        ["Critical", "High", "Medium", "Low"],
        fill_value=0
    )
)

print(risk_summary)


# 7. Risk percentages
print("\n========== RISK PERCENTAGES ==========")

for level, count in risk_summary.items():

    percentage = count / len(df) * 100

    print(f"{level}: {count} ({percentage:.2f}%)")


# 8. Average risk score
print("\n========== RISK SCORE SUMMARY ==========")

print("Average Risk Score:", round(df["risk_score"].mean(), 2))
print("Maximum Risk Score:", df["risk_score"].max())


# 9. High-risk customer analysis
print("\n========== HIGH-RISK CUSTOMERS ==========")

high_risk = df[
    df["risk_level"].isin(["Critical", "High"])
]

print("High-Risk Customers:", len(high_risk))

print(
    "Average Customer Lifetime Value:",
    round(high_risk["customer_lifetime_value"].mean(), 2)
)


# 10. Risk by CLV segment
print("\n========== RISK BY CLV SEGMENT ==========")

print(
    pd.crosstab(
        df["clv_segment"],
        df["risk_level"]
    )
)


# 11. Save risk analysis
output_columns = [
    "customer_id",
    "clv_segment",
    "customer_segment",
    "days_inactive",
    "inactivity_status",
    "previous_90d_transactions",
    "recent_90d_transactions",
    "transaction_change_pct",
    "inactivity_score",
    "value_score",
    "transaction_score",
    "risk_score",
    "risk_level"
]

risk_analysis = df[output_columns].copy()

risk_analysis.to_csv(
    PROCESSED_DIR / "customer_risk_scores.csv",
    index=False
)

print("\nSaved: customer_risk_scores.csv")

print("\n========== RISK SCORING COMPLETED ==========")