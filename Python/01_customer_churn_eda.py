import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Customer Churn Analytics — Exploratory Data Analysis

from pathlib import Path
df = pd.read_csv(Path(__file__).resolve().parents[1] / "Excel/Customer-Churn_Cleaned.csv")

print(df.shape)
print(df.head())
df.info()
print(df.describe())
print(df.isnull().sum())
print(df.duplicated().sum())
print(df["customerID"].duplicated().sum())
print(df.columns.tolist())
print(df.dtypes)
df["Churn"].value_counts()
df["Churn"].value_counts(normalize=True) * 100


# ============================================================
# 2. KEY BUSINESS KPIs
# ============================================================

total_customers = len(df)

churned_customers = (df["Churn"] == "Yes").sum()

churn_rate = (
    churned_customers / total_customers
) * 100

average_tenure = df["tenure"].mean()

monthly_revenue = df["MonthlyCharges"].sum()

revenue_at_risk = df["RevenueAtRisk"].sum()

annual_revenue_at_risk = df["AnnualRevenueAtRisk"].sum()

print("========== CUSTOMER CHURN KPIs ==========")
print("Total Customers:", total_customers)
print("Churned Customers:", churned_customers)
print("Churn Rate:", round(churn_rate, 2), "%")
print("Average Tenure:", round(average_tenure, 2), "months")
print("Monthly Revenue:", round(monthly_revenue, 2))
print("Revenue At Risk:", round(revenue_at_risk, 2))
print("Annual Revenue At Risk:", round(annual_revenue_at_risk, 2))

# Verify the churn numbers
print("\n========== CHURN DISTRIBUTION ==========")

print(df["Churn"].value_counts())

print("\nChurn Percentage:")
print(
    (df["Churn"].value_counts(normalize=True) * 100).round(2)
)


#Create your first proper EDA chart

churn_counts = df["Churn"].value_counts()

plt.figure(figsize=(8, 5))

plt.bar(
    churn_counts.index,
    churn_counts.values
)

plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")

plt.show()

#Churn by Contract

contract_analysis = (
    df.groupby("Contract")
      .agg(
          Total_Customers=("customerID", "count"),
          Churned_Customers=("Churn", lambda x: (x == "Yes").sum()),
          Revenue_At_Risk=("RevenueAtRisk", "sum")
      )
)

contract_analysis["Churn_Rate"] = (
    contract_analysis["Churned_Customers"]
    / contract_analysis["Total_Customers"]
    * 100
)

contract_analysis["Churn_Rate"] = (
    contract_analysis["Churn_Rate"].round(2)
)

contract_analysis["Revenue_At_Risk"] = (
    contract_analysis["Revenue_At_Risk"].round(2)
)

print(contract_analysis.sort_values(
    "Churn_Rate",
    ascending=False
))

#Visualize Contract Churn

contract_analysis["Churn_Rate"].sort_values(
    ascending=False
).plot(
    kind="bar",
    figsize=(8, 5)
)

plt.title("Churn Rate by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Churn Rate (%)")

plt.xticks(rotation=0)

plt.show()

#Churn by Tenure Group

tenure_analysis = (
    df.groupby("TenureGroup")
      .agg(
          Total_Customers=("customerID", "count"),
          Churned_Customers=("Churn", lambda x: (x == "Yes").sum()),
          Revenue_At_Risk=("RevenueAtRisk", "sum")
      )
)

tenure_analysis["Churn_Rate"] = (
    tenure_analysis["Churned_Customers"]
    / tenure_analysis["Total_Customers"]
    * 100
)

tenure_analysis["Churn_Rate"] = (
    tenure_analysis["Churn_Rate"].round(2)
)

tenure_analysis["Revenue_At_Risk"] = (
    tenure_analysis["Revenue_At_Risk"].round(2)
)

print(
    tenure_analysis.sort_values(
        "Churn_Rate",
        ascending=False
    )
)

#Churn by Internet Service

service_analysis = (
    df.groupby("InternetService")
      .agg(
          Total_Customers=("customerID", "count"),
          Churned_Customers=("Churn", lambda x: (x == "Yes").sum()),
          Revenue_At_Risk=("RevenueAtRisk", "sum")
      )
)

service_analysis["Churn_Rate"] = (
    service_analysis["Churned_Customers"]
    / service_analysis["Total_Customers"]
    * 100
)

service_analysis["Churn_Rate"] = (
    service_analysis["Churn_Rate"].round(2)
)

service_analysis["Revenue_At_Risk"] = (
    service_analysis["Revenue_At_Risk"].round(2)
)

print(
    service_analysis.sort_values(
        "Churn_Rate",
        ascending=False
    )
)

#Churn by Payment Method

payment_analysis = (
    df.groupby("PaymentMethod")
      .agg(
          Total_Customers=("customerID", "count"),
          Churned_Customers=("Churn", lambda x: (x == "Yes").sum()),
          Revenue_At_Risk=("RevenueAtRisk", "sum")
      )
)

payment_analysis["Churn_Rate"] = (
    payment_analysis["Churned_Customers"]
    / payment_analysis["Total_Customers"]
    * 100
)

payment_analysis["Churn_Rate"] = (
    payment_analysis["Churn_Rate"].round(2)
)

print(
    payment_analysis.sort_values(
        "Churn_Rate",
        ascending=False
    )
)

#Monthly Charges analysis

charge_analysis = (
    df.groupby("MonthlyChargeGroup")
      .agg(
          Total_Customers=("customerID", "count"),
          Churned_Customers=("Churn", lambda x: (x == "Yes").sum()),
          Revenue_At_Risk=("RevenueAtRisk", "sum")
      )
)

charge_analysis["Churn_Rate"] = (
    charge_analysis["Churned_Customers"]
    / charge_analysis["Total_Customers"]
    * 100
)

charge_analysis["Churn_Rate"] = (
    charge_analysis["Churn_Rate"].round(2)
)

print(
    charge_analysis.sort_values(
        "Churn_Rate",
        ascending=False
    )
)

#Demographic EDA

#Gender 
gender_analysis = pd.crosstab(
    df["Gender"],
    df["Churn"],
    normalize="index"
) * 100

print(gender_analysis.round(2))

#SeniorCitizen
senior_analysis = pd.crosstab(
    df["SeniorCitizen"],
    df["Churn"],
    normalize="index"
) * 100

print(senior_analysis.round(2))

#Partner
partner_analysis = pd.crosstab(
    df["Partner"],
    df["Churn"],
    normalize="index"
) * 100

print(partner_analysis.round(2))

#Dependents
dependents_analysis = pd.crosstab(
    df["Dependents"],
    df["Churn"],
    normalize="index"
) * 100

print(dependents_analysis.round(2))


#Tech Support

tech_support_analysis = (
    df.groupby("TechSupport")
      .agg(
          Total_Customers=("customerID", "count"),
          Churned_Customers=("Churn", lambda x: (x == "Yes").sum()),
          Revenue_At_Risk=("RevenueAtRisk", "sum")
      )
)

tech_support_analysis["Churn_Rate"] = (
    tech_support_analysis["Churned_Customers"]
    / tech_support_analysis["Total_Customers"]
    * 100
)

tech_support_analysis["Churn_Rate"] = (
    tech_support_analysis["Churn_Rate"].round(2)
)

print(
    tech_support_analysis.sort_values(
        "Churn_Rate",
        ascending=False
    )
)

#advanced Python analysis

segment_analysis = (
    df.groupby(
        ["Contract", "InternetService"]
    )
    .agg(
        Total_Customers=("customerID", "count"),
        Churned_Customers=("Churn", lambda x: (x == "Yes").sum()),
        Revenue_At_Risk=("RevenueAtRisk", "sum")
    )
)

segment_analysis["Churn_Rate"] = (
    segment_analysis["Churned_Customers"]
    / segment_analysis["Total_Customers"]
    * 100
)

segment_analysis["Churn_Rate"] = (
    segment_analysis["Churn_Rate"].round(2)
)

segment_analysis["Revenue_At_Risk"] = (
    segment_analysis["Revenue_At_Risk"].round(2)
)

print(
    segment_analysis.sort_values(
        "Revenue_At_Risk",
        ascending=False
    ).head(10)
)