import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load the dataset using pandas
df = pd.read_csv("adidas_raw.csv")
print("\nData: DATASET LOADED SUCCESSFULLY!")

# Inspect data (shape, columns, data types)
print("\n1.Shape of dataset (Rows, Columns):", df.shape)
print("\n2. Column Names:")
print(df.columns)
print("\n3. Data Types & Info:")
print(df.info())
print("\n4. First 5 Rows:")
print(df.head())

# Handle missing values and duplicates
# Remove duplicate rows
df = df.drop_duplicates()
# Fill missing numeric values with median
numeric_cols = df.select_dtypes(include=np.number).columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].median())
print("\nMissing values handled and duplicates removed.")

#Convert whole number columns to integer
int_columns = ["Order_ID", "Units_Sold", "Discount", "Customer_Age"]
for col in int_columns:
    df[col] = df[col].astype("int64")


# Convert date column to datetime format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
print("\nOrder_Date converted to datetime format.")

# Create new columns
# Create Cost column
df["Cost"] = df["Revenue"] - df["Profit"]
# Month from Order Date
df["Month"] = df["Order_Date"].dt.to_period("M")
print("\nNew Columns Created: Cost and Month")

# Perform Analysis
# Total Revenue and Profit by Month
monthly_summary = df.groupby("Month").agg({
    "Revenue": "sum",
    "Profit": "sum"
}).reset_index()
print("\nTotal Revenue & Profit by Month:")
print(monthly_summary)

# Top 5 Products by Revenue
top_products = (
    df.groupby("Product_Name")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)
print("\nTop 5 Products by Revenue:")
print(top_products)

# Sales by Region
region_sales = df.groupby("Region")["Revenue"].sum()
print("\nRevenue by Region:")
print(region_sales)

# Outliers in Sales Values
Q1 = df["Revenue"].quantile(0.25)
Q3 = df["Revenue"].quantile(0.75)
IQR = Q3 - Q1
outliers = df[(df["Revenue"] < Q1 - 1.5 * IQR) |
              (df["Revenue"] > Q3 + 1.5 * IQR)]

print("\nOutliers in Revenue:")
print(outliers)

# Create Visualizations
# Monthly Sales Trend (Line Chart)
plt.figure()

months = monthly_summary["Month"].astype(str)
revenue = monthly_summary["Revenue"]

# Plot main line
plt.plot(months, revenue, marker='o')

# Find highest and lowest
max_value = revenue.max()
min_value = revenue.min()

max_index = revenue.idxmax()
min_index = revenue.idxmin()

# Highlight highest point (Green)
plt.scatter(months[max_index], max_value, 
            color='green', s=150, label='Highest Sales')

# Highlight lowest point (Red)
plt.scatter(months[min_index], min_value, 
            color='red', s=150, label='Lowest Sales')

# Add value labels
for i, value in enumerate(revenue):
    plt.text(i, value, f"{value:.0f}",
             ha='center', va='bottom')

plt.xticks(rotation=90)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.legend()
plt.tight_layout()
plt.savefig("monthly_revenue.png")
plt.show()


# Sales by Region (Bar Chart)
# Sort from highest to lowest
region_sales_sorted = region_sales.sort_values(ascending=False)

# Calculate percentage
total_revenue = region_sales_sorted.sum()
percentage = (region_sales_sorted / total_revenue) * 100

# Create bar chart
# Calculate percentage
total_revenue = region_sales.sum()
percentage = (region_sales / total_revenue) * 100

# Create bar chart
plt.figure()
ax = region_sales.plot(kind="bar", color="blue")

plt.title("Revenue by Region (%)")
plt.xlabel("Region")
plt.ylabel("Total Revenue")

# Add percentage labels on top
for i, value in enumerate(region_sales):
    plt.text(i, value, f"{percentage.iloc[i]:.1f}%", 
             ha='center', va='bottom')

plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("revenue_by_region.png")
plt.show()


# Group revenue by Gender
gender_revenue = df.groupby("Gender")["Revenue"].sum()

plt.figure()
plt.pie(
    gender_revenue,
    labels=gender_revenue.index,
    autopct="%1.1f%%"
)
plt.title("Revenue Distribution by Gender")
plt.tight_layout()
plt.savefig("revenue_by_gender_pie.png")
plt.show()

# Save the cleaned dataset
df.to_csv("cleaned_adidassales_data.csv", index=False)
print("\nCleaned dataset saved as cleaned_adidassales_data.csv")
print("SALES ANALYSIS DONE!!!")