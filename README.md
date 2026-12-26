# E-commerce Exploratory Data Analysis (EDA)

## Project Overview

This project focuses on performing Exploratory Data Analysis (EDA) on an E-commerce orders dataset using Python.

The main objective is to analyze order information, understand customer purchasing patterns, identify sales trends, detect outliers, and extract meaningful business insights.

## Project Objectives

- Analyze the E-commerce dataset.
- Calculate basic descriptive statistics.
- Identify product-wise sales patterns.
- Analyze monthly and yearly sales trends.
- Identify potential outliers.
- Visualize important business insights.
- Generate a cleaned dataset.

## Dataset Information

- Dataset: E-commerce Orders
- Total Records: 1,200
- Total Columns: 14
- File Format: Excel (.xlsx)

### Important Columns

| Column | Description |
|---|---|
| OrderID | Unique order identifier |
| Date | Order date |
| CustomerID | Customer identifier |
| Product | Product name |
| Quantity | Number of products ordered |
| UnitPrice | Price per unit |
| PaymentMethod | Payment method |
| OrderStatus | Order status |
| ItemsInCart | Number of items in cart |
| CouponCode | Applied coupon |
| ReferralSource | Customer referral source |
| TotalPrice | Total order price |

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook / VS Code

## Project Workflow

1. Data Loading
2. Data Inspection
3. Data Cleaning
4. Descriptive Statistics
5. Product Analysis
6. Sales Trend Analysis
7. Outlier Detection
8. Data Visualization
9. Business Insights
10. Exporting Cleaned Data

## Key Findings

- Total Orders: 1,200
- Total Order Value: 1,264,761.96
- Average Order Value: 1,053.97
- Most Ordered Product: Printer
- Highest Revenue Product: Chair
- Most Used Payment Method: Online
- Most Common Order Status: Cancelled
- Potential Outliers: 8

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Python file

```bash
python eda_analysis.py
```

## Project Outputs

The project generates:

- Cleaned E-commerce dataset
- Product-wise revenue chart
- Monthly sales trend chart
- Order status distribution chart
- Payment method chart
- Outlier detection box plot
- Correlation heatmap

## Conclusion

This project demonstrates the use of Python for data cleaning, exploratory data analysis, statistical analysis, and data visualization.

The analysis provides useful insights into product performance, order distribution, payment preferences, and sales patterns.

---

**Project Category:** Data Analytics

**Project Type:** Exploratory Data Analysis (EDA)
