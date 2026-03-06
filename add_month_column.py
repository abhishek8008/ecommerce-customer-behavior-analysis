"""
Add Month column to e-commerce dataset for monthly sales trend analysis
"""

import pandas as pd

print("=" * 80)
print("ADDING MONTH COLUMN")
print("=" * 80)

# Load the dataset
df = pd.read_csv('data/ecommerce_data.csv')
print(f"\n✓ Loaded dataset: {len(df):,} rows, {len(df.columns)} columns")

# Convert OrderDate to datetime if not already
df['OrderDate'] = pd.to_datetime(df['OrderDate'])
print(f"✓ OrderDate converted to datetime format")

# Extract Month from OrderDate
df['Month'] = df['OrderDate'].dt.month
print(f"✓ Added 'Month' column (extracted from OrderDate)")

# Also add MonthName for better readability
df['MonthName'] = df['OrderDate'].dt.month_name()
print(f"✓ Added 'MonthName' column for better readability")

# Display first few rows to verify
print("\n" + "=" * 80)
print("FIRST 10 ROWS WITH MONTH COLUMNS")
print("=" * 80)
print(df[['OrderID', 'OrderDate', 'Month', 'MonthName', 'Revenue']].head(10))

# Monthly sales analysis
print("\n" + "=" * 80)
print("MONTHLY SALES TREND ANALYSIS")
print("=" * 80)

monthly_stats = df.groupby('Month').agg({
    'OrderID': 'count',
    'Revenue': ['sum', 'mean']
}).round(2)
monthly_stats.columns = ['Total Orders', 'Total Revenue', 'Avg Order Value']

# Add month names for display
month_names = {1: 'Jan', 2: 'Feb', 3: 'Mar', 4: 'Apr', 5: 'May', 6: 'Jun',
               7: 'Jul', 8: 'Aug', 9: 'Sep', 10: 'Oct', 11: 'Nov', 12: 'Dec'}
monthly_stats.index = monthly_stats.index.map(month_names)

print("\nMonthly Sales Summary:")
print(monthly_stats)

# Find best and worst months
print("\n" + "=" * 80)
print("KEY INSIGHTS")
print("=" * 80)

# Convert back to numeric for analysis
month_revenue = df.groupby('Month')['Revenue'].sum().sort_values(ascending=False)
month_orders = df.groupby('Month')['OrderID'].count().sort_values(ascending=False)

best_revenue_month = month_names[month_revenue.index[0]]
best_revenue = month_revenue.iloc[0]
worst_revenue_month = month_names[month_revenue.index[-1]]
worst_revenue = month_revenue.iloc[-1]

print(f"\nRevenue Performance:")
print(f"  Best Month: {best_revenue_month} - ${best_revenue:,.2f}")
print(f"  Worst Month: {worst_revenue_month} - ${worst_revenue:,.2f}")

best_orders_month = month_names[month_orders.index[0]]
best_orders = month_orders.iloc[0]

print(f"\nOrder Volume:")
print(f"  Most Orders: {best_orders_month} - {best_orders:,} orders")

# Save updated dataset
df.to_csv('data/ecommerce_data.csv', index=False)
print(f"\n✓ Dataset updated and saved: data/ecommerce_data.csv")
print(f"  Total columns: {len(df.columns)}")
print(f"  New columns: Month, MonthName")

print("\n" + "=" * 80)
print("✅ MONTH COLUMN ADDED SUCCESSFULLY!")
print("=" * 80)
