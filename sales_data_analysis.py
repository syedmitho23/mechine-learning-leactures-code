import pandas as pd
import numpy as np
from datetime import datetime

# Load the data
print("=" * 60)
print("SALES DATA ANALYSIS WITH PANDAS")
print("=" * 60)

df = pd.read_csv('sales_tool_project/sales_data.csv')

# ===== 1. INITIAL DATA EXPLORATION =====
print("\n1. DATASET OVERVIEW")
print("-" * 60)
print(f"Shape: {df.shape[0]} rows, {df.shape[1]} columns")
print(f"\nFirst few records:")
print(df.head())

print(f"\nData types:")
print(df.dtypes)

print(f"\nMissing values:")
print(df.isnull().sum())

# ===== 2. DATA CLEANING =====
print("\n2. DATA CLEANING")
print("-" * 60)

# Fill missing customer names
df['Customer_Name'] = df['Customer_Name'].fillna('Unknown Customer')

# Fill missing customer age with median
median_age = df['Customer_Age'].median()
df['Customer_Age'] = df['Customer_Age'].fillna(median_age)

# Fill missing region with 'Unknown'
df['Region'] = df['Region'].fillna('Unknown')

print("✓ Missing values filled successfully")
print(f"Customer Age - Filled with median: {median_age}")

# Convert Date to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Create calculated column for total sales
df['Total_Sales'] = df['Quantity'] * df['Price']

print("\n✓ New column created: Total_Sales (Quantity × Price)")
print(df.head())

# ===== 3. BASIC STATISTICS =====
print("\n3. BASIC STATISTICS")
print("-" * 60)

print("\nNumerical Summary:")
print(df[['Quantity', 'Price', 'Customer_Age', 'Total_Sales']].describe())

print("\nCategorical Summary:")
print(f"\nCategories: {df['Category'].unique()}")
print(f"Total Products: {df['Product'].nunique()}")
print(f"Regions: {df['Region'].unique()}")
print(f"Status Distribution:\n{df['Status'].value_counts()}")

# ===== 4. SALES ANALYSIS =====
print("\n4. SALES ANALYSIS")
print("-" * 60)

# Total Sales
total_sales = df['Total_Sales'].sum()
print(f"\nTotal Sales Revenue: ${total_sales:,.2f}")
print(f"Average Transaction Value: ${df['Total_Sales'].mean():,.2f}")
print(f"Highest Single Transaction: ${df['Total_Sales'].max():,.2f}")
print(f"Lowest Single Transaction: ${df['Total_Sales'].min():,.2f}")

# Sales by Category
print("\n--- Sales by Category ---")
sales_by_category = df.groupby('Category').agg({
    'Total_Sales': ['sum', 'mean', 'count'],
    'Quantity': 'sum'
}).round(2)
sales_by_category.columns = ['Total Revenue', 'Avg Transaction', 'Count', 'Total Qty']
print(sales_by_category)

# Sales by Region
print("\n--- Sales by Region ---")
sales_by_region = df.groupby('Region').agg({
    'Total_Sales': ['sum', 'count'],
    'Customer_Age': 'mean'
}).round(2)
sales_by_region.columns = ['Total Revenue', 'Transactions', 'Avg Customer Age']
print(sales_by_region)

# Top 5 Products
print("\n--- Top 5 Products by Revenue ---")
top_products = df.groupby('Product').agg({
    'Total_Sales': 'sum',
    'Quantity': 'sum'
}).sort_values('Total_Sales', ascending=False).head()
top_products.columns = ['Revenue', 'Units Sold']
print(top_products)

# ===== 5. CUSTOMER ANALYSIS =====
print("\n5. CUSTOMER ANALYSIS")
print("-" * 60)

# Customer spending
print("\n--- Customer Spending ---")
customer_spending = df.groupby('Customer_Name').agg({
    'Total_Sales': 'sum',
    'Transaction_ID': 'count',
    'Customer_Age': 'first'
}).sort_values('Total_Sales', ascending=False)
customer_spending.columns = ['Total Spent', 'Transactions', 'Age']
print(customer_spending)

# Age group analysis
df['Age_Group'] = pd.cut(df['Customer_Age'], 
                          bins=[0, 25, 35, 45, 100], 
                          labels=['18-25', '26-35', '36-45', '45+'])
print("\n--- Sales by Age Group ---")
age_analysis = df.groupby('Age_Group').agg({
    'Total_Sales': ['sum', 'mean'],
    'Transaction_ID': 'count'
}).round(2)
age_analysis.columns = ['Total Revenue', 'Avg Transaction', 'Count']
print(age_analysis)

# ===== 6. STATUS ANALYSIS =====
print("\n6. ORDER STATUS ANALYSIS")
print("-" * 60)

status_analysis = df.groupby('Status').agg({
    'Total_Sales': 'sum',
    'Transaction_ID': 'count',
    'Quantity': 'sum'
})
status_analysis.columns = ['Revenue', 'Count', 'Units']
status_analysis['Percentage'] = (status_analysis['Count'] / status_analysis['Count'].sum() * 100).round(1)
print(status_analysis)

# ===== 7. FILTERING & CONDITIONAL ANALYSIS =====
print("\n7. FILTERED ANALYSIS")
print("-" * 60)

# Completed orders only
completed_df = df[df['Status'] == 'Completed']
print(f"\nCompleted Orders: {len(completed_df)} orders")
print(f"Completed Sales: ${completed_df['Total_Sales'].sum():,.2f}")

# High-value transactions (> $1000)
high_value = df[df['Total_Sales'] > 1000]
print(f"\nHigh-Value Transactions (>$1000): {len(high_value)}")
print(high_value[['Transaction_ID', 'Product', 'Customer_Name', 'Total_Sales', 'Region']])

# Electronics category performance
electronics = df[df['Category'] == 'Electronics']
print(f"\nElectronics Category:")
print(f"  Total Revenue: ${electronics['Total_Sales'].sum():,.2f}")
print(f"  Average Price: ${electronics['Price'].mean():,.2f}")
print(f"  Transaction Count: {len(electronics)}")

# ===== 8. EXPORT RESULTS =====
print("\n8. EXPORTING RESULTS")
print("-" * 60)

# Export cleaned data
df.to_csv('sales_analysis_cleaned.csv', index=False)
print("✓ Cleaned data exported to: sales_analysis_cleaned.csv")

# Export summary report
with open('sales_analysis_report.txt', 'w') as f:
    f.write("SALES DATA ANALYSIS REPORT\n")
    f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.write("=" * 60 + "\n\n")
    f.write(f"Total Records: {len(df)}\n")
    f.write(f"Total Revenue: ${total_sales:,.2f}\n")
    f.write(f"Completed Orders: {len(completed_df)}\n")
    f.write(f"Pending Orders: {len(df[df['Status'] == 'Pending'])}\n")

print("✓ Summary report exported to: sales_analysis_report.txt")

print("\n" + "=" * 60)
print("ANALYSIS COMPLETE!")
print("=" * 60)
