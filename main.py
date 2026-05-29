import pandas as pd
import matplotlib.pyplot as pl
import seaborn as sns
import os

# =========================================
# LOAD DATA
# =========================================

df = pd.read_csv(
    "data/online_retail.csv",
    encoding="latin1"
)

# =========================================
# DATA CLEANING
# =========================================

# Remove null values
df.dropna(inplace=True)

# Remove negative and zero values
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

# Convert date column
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Create new columns
df["TotalSales"] = df["Quantity"] * df["UnitPrice"]

df["Month"] = df["InvoiceDate"].dt.month

df["Year"] = df["InvoiceDate"].dt.year

df["DayName"] = df["InvoiceDate"].dt.day_name()

# Create images folder
os.makedirs("images", exist_ok=True)

# =========================================
# DATA PREVIEW
# =========================================

print("\n===== DATA PREVIEW =====")

print(df.head())

# =========================================
# KPI METRICS
# =========================================

total_sales = df["TotalSales"].sum()

total_orders = df["InvoiceNo"].nunique()

total_customers = df["CustomerID"].nunique()

average_sales = df["TotalSales"].mean()

total_products = df["Description"].nunique()

print("\n===== KPI METRICS =====")

print("Total Sales:", round(total_sales, 2))

print("Total Orders:", total_orders)

print("Total Customers:", total_customers)

print("Average Sales:", round(average_sales, 2))

print("Total Products:", total_products)

# =========================================
# TOP 10 PRODUCTS
# =========================================

top_products = (
    df.groupby("Description")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n===== TOP 10 PRODUCTS =====")

print(top_products)

pl.figure(figsize=(12, 6))

top_products.plot(kind="bar")

pl.title("Top 10 Products by Sales")

pl.xlabel("Products")

pl.ylabel("Sales")

pl.xticks(rotation=45)

pl.tight_layout()

pl.savefig("images/top_products.png")

pl.show()

# =========================================
# SALES BY COUNTRY
# =========================================

country_sales = (
    df.groupby("Country")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n===== SALES BY COUNTRY =====")

print(country_sales)

pl.figure(figsize=(12, 6))

country_sales.plot(kind="bar")

pl.title("Top 10 Countries by Sales")

pl.xlabel("Country")

pl.ylabel("Sales")

pl.xticks(rotation=45)

pl.tight_layout()

pl.savefig("images/country_sales.png")

pl.show()

# =========================================
# MONTHLY SALES TREND
# =========================================

monthly_sales = (
    df.groupby("Month")["TotalSales"]
    .sum()
    .sort_index()
)

print("\n===== MONTHLY SALES =====")

print(monthly_sales)

pl.figure(figsize=(10, 5))

monthly_sales.plot(
    kind="line",
    marker="o"
)

pl.title("Monthly Sales Trend")

pl.xlabel("Month")

pl.ylabel("Sales")

pl.grid(True)

pl.tight_layout()

pl.savefig("images/monthly_sales.png")

pl.show()

# =========================================
# YEARLY SALES
# =========================================

yearly_sales = (
    df.groupby("Year")["TotalSales"]
    .sum()
)

print("\n===== YEARLY SALES =====")

print(yearly_sales)

pl.figure(figsize=(8, 5))

yearly_sales.plot(
    kind="line",
    marker="o"
)

pl.title("Yearly Sales Performance")

pl.xlabel("Year")

pl.ylabel("Sales")

pl.grid(True)

pl.tight_layout()

pl.savefig("images/yearly_sales.png")

pl.show()

# =========================================
# TOP 10 CUSTOMERS
# =========================================

top_customers = (
    df.groupby("CustomerID")["TotalSales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\n===== TOP 10 CUSTOMERS =====")

print(top_customers)

pl.figure(figsize=(12, 6))

top_customers.plot(kind="bar")

pl.title("Top 10 Customers")

pl.xlabel("Customer ID")

pl.ylabel("Sales")

pl.xticks(rotation=45)

pl.tight_layout()

pl.savefig("images/top_customers.png")

pl.show()

# =========================================
# SALES BY DAY
# =========================================

day_sales = (
    df.groupby("DayName")["TotalSales"]
    .sum()
)

print("\n===== SALES BY DAY =====")

print(day_sales)

pl.figure(figsize=(10, 5))

day_sales.plot(kind="bar")

pl.title("Sales By Day")

pl.xlabel("Day")

pl.ylabel("Sales")

pl.xticks(rotation=45)

pl.tight_layout()

pl.savefig("images/day_sales.png")

pl.show()

# =========================================
# HEATMAP ANALYSIS
# =========================================

pl.figure(figsize=(10, 6))

sns.heatmap(
    df.select_dtypes(include="number").corr(),
    annot=True,
    cmap="coolwarm"
)

pl.title("Correlation Heatmap")

pl.tight_layout()

pl.savefig("images/correlation_heatmap.png")

pl.show()

# =========================================
# STACKED BAR CHART
# =========================================

stacked_data = df.pivot_table(
    values="TotalSales",
    index="Year",
    columns="Country",
    aggfunc="sum"
)

top5_countries = country_sales.head(5).index

stacked_data = stacked_data[top5_countries]

stacked_data.plot(
    kind="bar",
    stacked=True,
    figsize=(12, 6)
)

pl.title("Yearly Sales by Top Countries")

pl.xlabel("Year")

pl.ylabel("Sales")

pl.xticks(rotation=0)

pl.tight_layout()

pl.savefig("images/stacked_sales_chart.png")

pl.show()

# =========================================
# SALES DISTRIBUTION
# =========================================

pl.figure(figsize=(10, 5))

sns.histplot(df["TotalSales"], bins=50)

pl.title("Sales Distribution")

pl.xlabel("Sales")

pl.ylabel("Frequency")

pl.tight_layout()

pl.savefig("images/sales_distribution.png")

pl.show()

# =========================================
# SUCCESS MESSAGE
# =========================================

print("\nAdvanced Retail Sales Analysis Completed Successfully.")