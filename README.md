# Customer Churn & Retention Analysis

## 📌 Project Overview

Customer Churn & Retention Analysis is a data analytics project focused on identifying inactive customers, analyzing customer transaction behaviour, and understanding customer retention patterns.

The project uses Python, Pandas, PostgreSQL, SQL, and Power BI to process and analyze customer and transaction data. It applies an inactivity-based approach to identify customers who have not made transactions for 30, 60, or 90 days and uses rule-based risk scoring to prioritize customer retention efforts.

## 🎯 Project Objectives

- Analyze customer and transaction data.
- Clean and validate raw datasets.
- Identify inactive customers based on their last transaction date.
- Analyze customer activity and transaction patterns.
- Segment customers based on engagement and Customer Lifetime Value (CLV).
- Identify high-risk customers using rule-based risk scoring.
- Generate actionable insights to support customer retention strategies.

## 🛠️ Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| PostgreSQL | Database management |
| SQL | Customer and transaction analysis |
| Power BI | Data visualization and dashboard development |

## 📂 Project Structure

```text
Customer Churn Analysis/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── python/
│   ├── 01_data_audit.py
│   ├── 01b_data_validation.py
│   ├── 02_data_cleaning.py
│   ├── 03_monthly_activity.py
│   ├── 04_churn_definition.py
│   ├── 05_feature_engineering.py
│   ├── 06_eda_analysis.py
│   ├── 07_customer_segmentation.py
│   ├── 08_risk_scoring.py
│   └── 09_business_insights.py
│
├── sql/
│   ├── 01_database_setup.sql
│   ├── 02_customer_analysis.sql
│   ├── 03_transaction_analysis.sql
│   └── 04_churn_analysis.sql
│
├── powerbi/
│   └── Customer_Churn_Dashboard.pbix
│
├── reports/
│   └── Project_Report.pdf
│
└── README.md
```

## 🔄 Project Workflow

### 1. Data Auditing & Validation
- Inspected the raw customer and transaction datasets.
- Checked missing values, duplicate records, and data consistency.
- Validated transaction dates and customer records.

### 2. Data Cleaning
- Removed duplicate transaction records after validation.
- Handled data quality issues.
- Prepared cleaned datasets for further analysis.

### 3. Data Analysis Using Python
- Analyzed customer transaction activity.
- Calculated monthly customer activity.
- Defined inactivity-based churn categories.
- Performed exploratory data analysis (EDA).

### 4. Customer Segmentation
- Analyzed customers based on transaction behaviour.
- Grouped customers into engagement segments.
- Examined customer value using CLV categories.

### 5. SQL Analysis Using PostgreSQL
- Created database tables and loaded the processed data.
- Used SQL queries to analyze customer activity.
- Identified customers inactive for 30, 60, and 90+ days.
- Analyzed customer segments and retention priorities.

### 6. Customer Risk Scoring
- Applied rule-based risk scoring.
- Classified customers into risk categories.
- Identified customers requiring retention attention.

### 7. Power BI Visualization
- Planned dashboard analysis for customer inactivity.
- Customer segmentation and transaction trends.
- Customer risk levels and retention priorities.

## 📊 Key Project Findings

The analysis covered **48,723 customers** and approximately **3.15 million transaction records**.

| Metric | Result |
|---|---:|
| Total Customers | 48,723 |
| Transactions Before Cleaning | 3,159,157 |
| Transactions After Cleaning | 3,159,055 |
| Customers Inactive for 30+ Days | 9,755 |
| Customers Inactive for 60+ Days | 2,736 |
| Customers Inactive for 90+ Days | 780 |
| High/Critical Risk Customers | 5,256 |

### Customer Inactivity Distribution

| Inactivity Category | Customers |
|---|---:|
| Active (<30 days) | 38,968 |
| Inactive (30–59 days) | 7,019 |
| Inactive (60–89 days) | 1,956 |
| Inactive (90+ days) | 780 |

**Key Observation:** Approximately 20.02% of customers had no transactions for 30 days or more as of the analysis reference date.

## 💡 Business Insights

- Identified customers showing signs of inactivity.
- Highlighted customers requiring early retention attention.
- Compared inactivity patterns across customer segments.
- Identified high-value inactive customers for retention prioritization.
- Applied risk scoring to help prioritize customer engagement efforts.

## 📌 Important Note

In this project, churn is defined using customer transaction inactivity rather than confirmed account cancellation. The risk categories are based on predefined business rules and should not be interpreted as predictions from a machine learning model.

## 🚀 Future Improvements

- Complete and enhance the Power BI dashboard.
- Add more interactive customer retention reports.
- Automate the data cleaning and analysis workflow.
- Monitor customer inactivity trends over time.
- Develop and evaluate predictive churn models as a future extension.

## 👨‍💻 Author

**Bhavya Kumar**

Bachelor of Computer Applications (BCA)

**Areas of Interest:** Data Analytics | Business Intelligence | SQL | Data Visualization
