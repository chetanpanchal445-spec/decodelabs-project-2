# PROJECT 2: E-COMMERCE EXPLORATORY DATA ANALYSIS (EDA)

# STEP 1: Import Libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path

# STEP 2: Set Project Paths

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "data" / "Dataset for Data Analytics.xlsx"

OUTPUT_DIR = BASE_DIR / "reports"

FIGURE_DIR = OUTPUT_DIR / "figures"

OUTPUT_DIR.mkdir(exist_ok=True)
FIGURE_DIR.mkdir(exist_ok=True)

# STEP 3: Load Dataset

df = pd.read_excel(DATA_PATH)

print("\n========== DATASET LOADED ==========")

print(df.head())

# STEP 4: Dataset Inspection

print("\nDataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())

# STEP 5: Data Quality Check

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# STEP 6: Data Cleaning

# Convert Date into datetime format
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# Replace missing coupon codes
df["CouponCode"] = df["CouponCode"].fillna("No Coupon")

# Remove duplicate rows if present
df = df.drop_duplicates()

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# STEP 7: Descriptive Statistics

numeric_columns = ["Quantity", "UnitPrice", "ItemsInCart", "TotalPrice"]

print("\nMean Values:")
print(df[numeric_columns].mean())

print("\nMedian Values:")
print(df[numeric_columns].median())

print("\nCount Values:")
print(df[numeric_columns].count())

print("\nMinimum Values:")
print(df[numeric_columns].min())

print("\nMaximum Values:")
print(df[numeric_columns].max())

# STEP 8: Product Analysis

product_count = df["Product"].value_counts()

product_revenue = (
    df.groupby("Product")["TotalPrice"]
    .sum()
    .sort_values(ascending=False)
)

print("\nProduct-wise Order Count:")
print(product_count)

print("\nProduct-wise Revenue:")
print(product_revenue)

print("\nMost Ordered Product:", product_count.idxmax())

print("Highest Revenue Product:", product_revenue.idxmax())

# STEP 9: Time Trend Analysis

df["Year"] = df["Date"].dt.year

monthly_sales = (
    df.groupby(df["Date"].dt.to_period("M"))["TotalPrice"]
    .sum()
)

yearly_sales = (
    df.groupby("Year")["TotalPrice"]
    .sum()
)

print("\nMonthly Sales:")
print(monthly_sales)

print("\nYearly Sales:")
print(yearly_sales)

# STEP 10: Outlier Detection Using IQR

Q1 = df["TotalPrice"].quantile(0.25)

Q3 = df["TotalPrice"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR

upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["TotalPrice"] < lower_limit) |
    (df["TotalPrice"] > upper_limit)
]

print("\nTotal Potential Outliers:", len(outliers))

# STEP 11: Payment Method Analysis

payment_count = df["PaymentMethod"].value_counts()

print("\nPayment Method Distribution:")
print(payment_count)

# STEP 12: Order Status Analysis

status_count = df["OrderStatus"].value_counts()

status_revenue = df.groupby("OrderStatus")["TotalPrice"].sum()

print("\nOrder Status Distribution:")
print(status_count)

print("\nOrder Status-wise Order Value:")
print(status_revenue)

# STEP 13: Referral Source Analysis

referral_count = df["ReferralSource"].value_counts()

print("\nReferral Source Distribution:")
print(referral_count)

# STEP 14: Data Visualization

sns.set_theme(style="whitegrid")

# 14.1 Product-wise Revenue

plt.figure(figsize=(10, 5))

product_revenue.sort_values().plot(kind="barh")

plt.title("Product-wise Revenue")

plt.xlabel("Total Revenue")

plt.ylabel("Product")

plt.tight_layout()

plt.savefig(FIGURE_DIR / "product_revenue.png")

plt.show()

# 14.2 Monthly Sales Trend

plt.figure(figsize=(12, 5))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")

plt.xlabel("Month")

plt.ylabel("Total Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(FIGURE_DIR / "monthly_sales.png")

plt.show()

# 14.3 Order Status Distribution

plt.figure(figsize=(7, 7))

plt.pie(
    status_count,
    labels=status_count.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Order Status Distribution")

plt.savefig(FIGURE_DIR / "order_status.png")

plt.show()

# 14.4 Payment Method Analysis

plt.figure(figsize=(9, 5))

sns.barplot(
    x=payment_count.index,
    y=payment_count.values
)

plt.title("Orders by Payment Method")

plt.xlabel("Payment Method")

plt.ylabel("Number of Orders")

plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig(FIGURE_DIR / "payment_analysis.png")

plt.show()

# 14.5 Outlier Detection

plt.figure(figsize=(8, 5))

sns.boxplot(x=df["TotalPrice"])

plt.title("Total Price Outlier Detection")

plt.tight_layout()

plt.savefig(FIGURE_DIR / "outlier_detection.png")

plt.show()

# 14.6 Correlation Heatmap

numeric_data = df[numeric_columns]

correlation = numeric_data.corr()

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig(FIGURE_DIR / "correlation_heatmap.png")

plt.show()

# STEP 15: Final Business Insights

print("\n========== FINAL EDA REPORT ==========")

print("Total Orders:", len(df))

print("Total Order Value:", round(df["TotalPrice"].sum(), 2))

print("Average Order Value:", round(df["TotalPrice"].mean(), 2))

print("Median Order Value:", round(df["TotalPrice"].median(), 2))

print("Most Ordered Product:", product_count.idxmax())

print("Highest Revenue Product:", product_revenue.idxmax())

print("Most Used Payment Method:", payment_count.idxmax())

print("Most Common Order Status:", status_count.idxmax())

print("Total Potential Outliers:", len(outliers))

print("======================================")

# STEP 16: Export Cleaned Dataset

df.to_excel(
    OUTPUT_DIR / "Cleaned_Ecommerce_Dataset.xlsx",
    index=False
)

print("\nCleaned Dataset Exported Successfully!")

print("\nEDA PROJECT COMPLETED SUCCESSFULLY!")
