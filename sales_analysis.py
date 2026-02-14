import pandas as pd 

# Load dataset
df = pd.read_csv(r'C:\Users\aravi\Downloads\sales_data.csv')

# Display first rows
print("First 5 rows:")
print(df.head())

# Dataset info
print("\nShape:", df.shape)
print("\nColumns:", df.columns)

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Remove duplicates if any
df = df.drop_duplicates()

# Basic metrics
total_revenue = df['Total_Sales'].sum()
average_sale = df['Total_Sales'].mean()
max_sale = df['Total_Sales'].max()

# Best selling product
product_sales = df.groupby('Product')['Total_Sales'].sum()
best_product = product_sales.idxmax()

# Report
print("\n--- Sales Report ---")
print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Average Sale: ₹{average_sale:,.2f}")
print(f"Highest Sale: ₹{max_sale:,.2f}")
print(f"Best Selling Product: {best_product}")
