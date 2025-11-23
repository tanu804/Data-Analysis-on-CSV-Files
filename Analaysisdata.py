# ----------------------------------------------------

# sales data analysis using python

# ------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import os

print("Current Working Directory :",os.getcwd())
#1. load csv file
df = pd.read_csv(r"C:\Users\HP\Downloads\..zip")
print("First 5 rows of data :")
print(df.head())

#2. Basic info
print("\nData Summary")
print(df.info())

print("\nStatistics:")
print(df.describe())

#3. convert data column to datetime (if available)
if "Data" in df.columns:
    df["date"] = pd.to_datetime(df["date"])
    df["month"] = df["date"].dt.to_period("M")

    

# 4. Total SAles by product
if "Product" in df.columns and "Sales" in df.columns:
    sales_by_product = df.groupby("Product")["Sales"].sum()
    print("\nTotal Sales by Product:")
    print(sales_by_product)

#plot - sales by product
plt.figure(figsize=(8,5))
sales_by_product.plot(kind="bar")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.title("Sales by product")
plt.tight_layout()
plt.show

# 5. Monthly Sales Trend (if Date exists)
if "Date" in df.columns:
    sales_by_product = df.groupby("Month")["Sales"].sum()
    print("\nsales_by_month:")
    print(sales_by_product)

#plot - Sales by month
plt.figure(figsize=(8,5))
sales_by_month.plot(kind="line",marker="o")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.title("Monthly sales trend")
plt.tight_layout()
plt.show()

print("\n Analysis Compeleted Successfully!")