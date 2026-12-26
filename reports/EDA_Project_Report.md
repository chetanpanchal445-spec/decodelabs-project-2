
# E-commerce Exploratory Data Analysis (EDA)
## Project Report

### 1. Introduction

Exploratory Data Analysis (EDA) is an important process in data analytics. It helps understand datasets, identify patterns, detect unusual values, and extract meaningful insights.

In this project, Python was used to analyze an E-commerce orders dataset containing information about products, customers, orders, payments, and sales.

### 2. Project Objectives

- Understand the structure of the dataset.
- Identify and handle missing values.
- Calculate descriptive statistics.
- Analyze product-wise order performance.
- Identify monthly and yearly sales trends.
- Detect potential outliers.
- Visualize important data patterns.
- Generate meaningful business insights.

### 3. Dataset Description

Dataset Name: E-commerce Orders

File Format: Excel

Total Records: 1,200

Total Columns: 14

Important attributes include:

- OrderID
- Date
- CustomerID
- Product
- Quantity
- UnitPrice
- PaymentMethod
- OrderStatus
- ItemsInCart
- CouponCode
- ReferralSource
- TotalPrice

### 4. Tools and Technologies

| Technology | Purpose |
|---|---|
| Python | Data analysis |
| Pandas | Data manipulation |
| NumPy | Numerical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Excel | Dataset storage |

### 5. Data Cleaning

The following cleaning operations were performed:

1. Checked missing values.
2. Identified duplicate records.
3. Converted the Date column into datetime format.
4. Replaced missing CouponCode values with "No Coupon".
5. Removed duplicate records if present.

Data Quality Results:

- Missing CouponCode values: 309
- Missing values in other columns: 0
- Duplicate rows: 0
- Missing CouponCode values after cleaning: 0

### 6. Exploratory Data Analysis

The following analyses were performed:

**A. Descriptive Statistics**

Calculated:
- Mean
- Median
- Count
- Minimum
- Maximum
- Standard Deviation

**B. Product Analysis**

Analyzed the number of orders and total order value for each product.

**C. Time Trend Analysis**

Analyzed monthly and yearly order values to understand sales patterns.

**D. Payment Analysis**

Compared the distribution of different payment methods.

**E. Order Status Analysis**

Analyzed delivered, cancelled, returned, shipped, and pending orders.

**F. Outlier Detection**

Used the Interquartile Range (IQR) method to identify unusual TotalPrice values.

### 7. Data Visualization

The following visualizations were created:

1. Product-wise Revenue – Bar Chart
2. Monthly Sales Trend – Line Chart
3. Order Status Distribution – Pie Chart
4. Payment Method Analysis – Bar Chart
5. Total Price Outlier Detection – Box Plot
6. Correlation Analysis – Heatmap

### 8. Results and Key Findings

The analysis produced the following results:

| Metric | Result |
|---|---:|
| Total Orders | 1,200 |
| Total Order Value | 1,264,761.96 |
| Average Order Value | 1,053.97 |
| Median Order Value | 823.615 |
| Most Ordered Product | Printer |
| Highest Revenue Product | Chair |
| Most Used Payment | Online |
| Most Common Order Status | Cancelled |
| Potential Outliers | 8 |

### 9. Business Insights

1. Printer recorded the highest number of orders with 181 orders.

2. Chair generated the highest total order value of 195,620.11.

3. Online payment was the most frequently used payment method, with 258 orders.

4. Cancelled was the most common order status, with 250 orders.

5. The dataset contained 309 missing coupon code entries, which were handled during data cleaning.

6. Eight potential outliers were identified using the IQR method.

7. Product-wise and time-based analysis helped understand order distribution and sales patterns.

**Note:** Total Order Value represents the sum of TotalPrice across all order statuses. It should not be interpreted as realized revenue because cancelled and returned orders are also included.

### 10. Conclusion

This project provided practical experience in performing Exploratory Data Analysis using Python.

Data cleaning, statistical analysis, trend analysis, outlier detection, and visualization were used to understand the E-commerce dataset.

The analysis helped identify product performance, customer payment preferences, order status distribution, and unusual order values.

Overall, this project demonstrates how Python-based data analysis can convert raw data into meaningful business insights.

---

**Project:** E-commerce Exploratory Data Analysis

**Domain:** Data Analytics

**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn
