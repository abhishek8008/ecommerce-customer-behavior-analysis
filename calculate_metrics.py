"""
Calculate Key Business Metrics from E-Commerce Dataset
"""

import pandas as pd

print("=" * 80)
print("E-COMMERCE BUSINESS METRICS DASHBOARD")
print("=" * 80)

# Load the dataset
df = pd.read_csv('data/ecommerce_data.csv')
print(f"\n✓ Dataset loaded: {len(df):,} transactions")

# Calculate key business metrics
print("\n" + "=" * 80)
print("KEY BUSINESS METRICS")
print("=" * 80)

# 1. Total Revenue
total_revenue = df['Revenue'].sum()
print(f"\n💰 Total Revenue: ${total_revenue:,.2f}")

# 2. Total Orders
total_orders = len(df)
print(f"\n📦 Total Orders: {total_orders:,}")

# 3. Unique Customers
unique_customers = df['CustomerID'].nunique()
print(f"\n👥 Unique Customers: {unique_customers:,}")

# 4. Average Order Value
average_order_value = df['Revenue'].mean()
print(f"\n💳 Average Order Value: ${average_order_value:.2f}")

# Additional useful metrics
print("\n" + "=" * 80)
print("ADDITIONAL INSIGHTS")
print("=" * 80)

# Orders per customer
orders_per_customer = total_orders / unique_customers
print(f"\n📊 Average Orders per Customer: {orders_per_customer:.2f}")

# Customer Lifetime Value
customer_ltv = df.groupby('CustomerID')['Revenue'].sum().mean()
print(f"\n💎 Average Customer Lifetime Value: ${customer_ltv:.2f}")

# Total items sold
total_items = df['Quantity'].sum()
print(f"\n📦 Total Items Sold: {total_items:,}")

# Average items per order
avg_items_per_order = df['Quantity'].mean()
print(f"\n🛒 Average Items per Order: {avg_items_per_order:.2f}")

# Median order value
median_order_value = df['Revenue'].median()
print(f"\n📈 Median Order Value: ${median_order_value:.2f}")

# Revenue range
min_order = df['Revenue'].min()
max_order = df['Revenue'].max()
print(f"\n📉 Order Value Range: ${min_order:.2f} - ${max_order:.2f}")

# Summary table
print("\n" + "=" * 80)
print("METRICS SUMMARY TABLE")
print("=" * 80)

metrics_summary = pd.DataFrame({
    'Metric': [
        'Total Revenue',
        'Total Orders',
        'Unique Customers',
        'Average Order Value',
        'Median Order Value',
        'Customer Lifetime Value',
        'Orders per Customer',
        'Total Items Sold',
        'Average Items per Order'
    ],
    'Value': [
        f'${total_revenue:,.2f}',
        f'{total_orders:,}',
        f'{unique_customers:,}',
        f'${average_order_value:.2f}',
        f'${median_order_value:.2f}',
        f'${customer_ltv:.2f}',
        f'{orders_per_customer:.2f}',
        f'{total_items:,}',
        f'{avg_items_per_order:.2f}'
    ]
})

print(f"\n{metrics_summary.to_string(index=False)}")

print("\n" + "=" * 80)
print("✅ METRICS CALCULATED SUCCESSFULLY!")
print("=" * 80)
