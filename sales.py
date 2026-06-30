# ============================================================
# Retail Sales Performance & Customer Insights Analysis
# Technologies: Python, Pandas, NumPy, Matplotlib, Seaborn
# ============================================================

# --------------------------
# Import Libraries
# --------------------------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use("ggplot")

# --------------------------
# Load Dataset
# --------------------------

df = pd.read_csv("retail_sales.csv")

print("="*50)
print("First Five Rows")
print("="*50)
print(df.head())

# --------------------------
# Basic Information
# --------------------------

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

# --------------------------
# Data Cleaning
# --------------------------

df.drop_duplicates(inplace=True)

df.fillna(method='ffill', inplace=True)

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# --------------------------
# Data Wrangling
# --------------------------

df["Month"] = df["Order_Date"].dt.month_name()

df["Year"] = df["Order_Date"].dt.year

df["Average_Order_Value"] = df["Sales"] / df["Quantity"]

df["Profit_Margin"] = (df["Profit"] / df["Sales"]) * 100

print("\nData after Wrangling")
print(df.head())

# --------------------------
# Statistical Analysis
# --------------------------

print("\nSummary Statistics")
print(df.describe())

print("\nMean Sales:", df["Sales"].mean())

print("Median Sales:", df["Sales"].median())

print("Mode Sales:")
print(df["Sales"].mode())

print("Standard Deviation:", df["Sales"].std())

print("Variance:", df["Sales"].var())

print("\nCorrelation Matrix")
print(df.corr(numeric_only=True))

# --------------------------
# KPI Calculation
# --------------------------

print("\n================ KPI =================")

total_sales = df["Sales"].sum()
print("Total Sales:", round(total_sales,2))

total_profit = df["Profit"].sum()
print("Total Profit:", round(total_profit,2))

average_order_value = df["Sales"].mean()
print("Average Order Value:", round(average_order_value,2))

total_orders = df["Order_ID"].nunique()
print("Total Orders:", total_orders)

total_customers = df["Customer_ID"].nunique()
print("Total Customers:", total_customers)

average_discount = df["Discount"].mean()
print("Average Discount:", round(average_discount,2))

highest_category = df.groupby("Product_Category")["Sales"].sum().idxmax()
print("Highest Selling Category:", highest_category)

top_customer = df.groupby("Customer_ID")["Sales"].sum().idxmax()
print("Top Customer:", top_customer)

best_state = df.groupby("State")["Sales"].sum().idxmax()
print("Best State:", best_state)

best_month = df.groupby("Month")["Sales"].sum().idxmax()
print("Best Month:", best_month)


# --------------------------
# Data Visualization
# --------------------------

sns.set(font_scale=1.0)

# Monthly Sales Trend

plt.figure(figsize=(10,5))

monthly_sales = df.groupby("Month")["Sales"].sum()

monthly_sales.plot(marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)

plt.show()

# --------------------------

# Sales by Category

plt.figure(figsize=(8,5))

sns.barplot(
    data=df,
    x="Product_Category",
    y="Sales",
    estimator=sum
)

plt.title("Sales by Product Category")

plt.show()


# --------------------------

# Customer Segment

plt.figure(figsize=(7,5))

sns.countplot(
    data=df,
    x="Customer_Segment"
)

plt.title("Customer Segment Distribution")

plt.show()

# --------------------------

# Gender Distribution

plt.figure(figsize=(6,5))

sns.countplot(
    data=df,
    x="Gender"
)

plt.title("Gender Distribution")

plt.show()


# --------------------------

# Age Distribution

plt.figure(figsize=(8,5))

sns.histplot(
    df["Age"],
    bins=15,
    kde=True
)

plt.title("Age Distribution")

plt.show()


# --------------------------

# Correlation Heatmap

plt.figure(figsize=(10,6))

sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.show()


# --------------------------

# Top 10 Products

plt.figure(figsize=(10,5))

top_products = df.groupby("Product_Name")["Sales"].sum().sort_values(ascending=False).head(10)

top_products.plot(kind="bar")

plt.title("Top 10 Selling Products")

plt.xlabel("Product")

plt.ylabel("Sales")

plt.xticks(rotation=45)

plt.show()


# --------------------------

# Payment Mode

plt.figure(figsize=(6,5))

sns.countplot(
    data=df,
    x="Payment_Mode"
)

plt.title("Payment Mode Distribution")

plt.show()


# --------------------------

# Profit Distribution

plt.figure(figsize=(8,5))

sns.boxplot(
    x=df["Profit"]
)

plt.title("Profit Distribution")

plt.show()


# --------------------------

# Sales by State

plt.figure(figsize=(8,5))

state_sales = df.groupby("State")["Sales"].sum().sort_values()

state_sales.plot(kind="barh")

plt.title("Sales by State")

plt.xlabel("Sales")

plt.show()

# --------------------------

# Top 10 Customers

plt.figure(figsize=(10,5))

top_customers = df.groupby("Customer_ID")["Sales"].sum().sort_values(ascending=False).head(10)

top_customers.plot(kind="bar")

plt.title("Top 10 Customers")

plt.xlabel("Customer")

plt.ylabel("Sales")

plt.xticks(rotation=45)

plt.show()

# --------------------------

# Sales by Customer Segment

plt.figure(figsize=(8,5))

sns.barplot(
    data=df,
    x="Customer_Segment",
    y="Sales",
    estimator=np.mean
)

plt.title("Average Sales by Customer Segment")

plt.show()


# --------------------------
# Business Insights
# --------------------------

print("\n================ Business Insights ================\n")

print("1. Highest Selling Category:", highest_category)

print("2. Best Performing State:", best_state)

print("3. Best Sales Month:", best_month)

print("4. Total Profit Earned:", round(total_profit,2))

print("5. Average Order Value:", round(average_order_value,2))

print("6. Top Customer:", top_customer)

print("7. Average Discount:", round(average_discount,2))

print("8. Total Customers:", total_customers)

print("9. Total Orders:", total_orders)

print("10. Project Completed Successfully!")

print("\nRetail Sales Performance & Customer Insights Analysis Completed.")

