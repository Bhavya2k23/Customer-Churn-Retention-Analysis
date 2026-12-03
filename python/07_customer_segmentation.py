import pandas as pd
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

# Load customer features
df = pd.read_csv(
    PROCESSED_DIR / "customer_features.csv"
)

print("\n========== CUSTOMER SEGMENTATION ==========")

# 1. Create customer priority groups
def assign_priority(row):

    clv = str(row["clv_segment"]).strip().lower()
    inactivity = row["days_inactive"]

    if pd.isna(inactivity):
        return "Unknown"

    if clv == "platinum" and inactivity >= 90:
        return "Critical"

    elif clv == "platinum" and inactivity >= 30:
        return "High"

    elif clv == "gold" and inactivity >= 60:
        return "High"

    elif inactivity >= 30:
        return "Medium"

    else:
        return "Low"


df["retention_priority"] = df.apply(
    assign_priority,
    axis=1
)


# 2. Priority group summary
print("\n========== RETENTION PRIORITY SUMMARY ==========")

priority_summary = (
    df["retention_priority"]
    .value_counts()
    .reindex(
        ["Critical", "High", "Medium", "Low", "Unknown"],
        fill_value=0
    )
)

print(priority_summary)


# 3. Priority percentages
print("\n========== PRIORITY PERCENTAGES ==========")

for priority, count in priority_summary.items():

    percentage = count / len(df) * 100

    print(f"{priority}: {count} ({percentage:.2f}%)")


# 4. CLV segment analysis
print("\n========== CLV SEGMENT ANALYSIS ==========")

clv_summary = pd.crosstab(
    df["clv_segment"],
    df["retention_priority"]
)

print(clv_summary)


# 5. Customer inactivity analysis
print("\n========== INACTIVITY ANALYSIS ==========")

inactivity_summary = pd.crosstab(
    df["retention_priority"],
    df["inactivity_status"]
)

print(inactivity_summary)


# 6. High-priority customer details
print("\n========== HIGH-PRIORITY CUSTOMERS ==========")

high_priority = df[
    df["retention_priority"].isin(["Critical", "High"])
]

print("High-Priority Customers:", len(high_priority))

print(
    "Average Customer Lifetime Value:",
    round(high_priority["customer_lifetime_value"].mean(), 2)
)


# 7. Save segmentation results
output_columns = [
    "customer_id",
    "clv_segment",
    "customer_segment",
    "days_inactive",
    "inactivity_status",
    "customer_lifetime_value",
    "retention_priority"
]

customer_segmentation = df[output_columns].copy()

customer_segmentation.to_csv(
    PROCESSED_DIR / "customer_segmentation.csv",
    index=False
)

print("\nSaved: customer_segmentation.csv")

print("\n========== SEGMENTATION COMPLETED ==========")