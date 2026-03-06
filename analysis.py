"""
E-Commerce Data Analysis Script
Comprehensive analysis of customer behavior and sales patterns
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)

print("=" * 80)
print("E-COMMERCE DATA ANALYSIS")
print("=" * 80)

# Load data
df = pd.read_csv('data/ecommerce_data.csv')
df['OrderDate'] = pd.to_datetime(df['OrderDate'])
df['TotalAmount'] = df['Price'] * df['Quantity']

print(f"\n✓ Loaded {len(df):,} transactions")
print(f"  Date Range: {df['OrderDate'].min().date()} to {df['OrderDate'].max().date()}")

# ============================================================================
# 1. REVENUE ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("1. REVENUE ANALYSIS")
print("=" * 80)

total_revenue = df['TotalAmount'].sum()
avg_order_value = df['TotalAmount'].mean()
total_orders = len(df)

print(f"\nOverall Metrics:")
print(f"  Total Revenue: ${total_revenue:,.2f}")
print(f"  Total Orders: {total_orders:,}")
print(f"  Average Order Value: ${avg_order_value:.2f}")
print(f"  Total Items Sold: {df['Quantity'].sum():,}")

# Revenue by category
print(f"\nRevenue by Product Category:")
category_revenue = df.groupby('ProductCategory')['TotalAmount'].agg(['sum', 'count', 'mean'])
category_revenue.columns = ['Total Revenue', 'Orders', 'Avg Order Value']
category_revenue = category_revenue.sort_values('Total Revenue', ascending=False)
print(category_revenue)

# Top products
print(f"\nTop 10 Products by Revenue:")
product_revenue = df.groupby('ProductName')['TotalAmount'].sum().sort_values(ascending=False).head(10)
for i, (product, revenue) in enumerate(product_revenue.items(), 1):
    print(f"  {i}. {product}: ${revenue:,.2f}")

# ============================================================================
# 2. CUSTOMER ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("2. CUSTOMER ANALYSIS")
print("=" * 80)

# Customer metrics
customer_stats = df.groupby('CustomerID').agg({
    'OrderID': 'count',
    'TotalAmount': 'sum'
}).rename(columns={'OrderID': 'OrderCount', 'TotalAmount': 'TotalSpent'})

print(f"\nCustomer Metrics:")
print(f"  Total Customers: {len(customer_stats):,}")
print(f"  Average Orders per Customer: {customer_stats['OrderCount'].mean():.2f}")
print(f"  Average Customer Lifetime Value: ${customer_stats['TotalSpent'].mean():.2f}")
print(f"  Median Customer Lifetime Value: ${customer_stats['TotalSpent'].median():.2f}")

# Customer segmentation
print(f"\nCustomer Segmentation by Order Frequency:")
frequency_segments = pd.cut(customer_stats['OrderCount'], 
                           bins=[0, 1, 3, 5, 100],
                           labels=['One-time', 'Casual', 'Regular', 'Loyal'])
print(frequency_segments.value_counts().sort_index())

# Top customers
print(f"\nTop 10 Customers by Revenue:")
top_customers = customer_stats.sort_values('TotalSpent', ascending=False).head(10)
for i, (customer_id, row) in enumerate(top_customers.iterrows(), 1):
    print(f"  {i}. {customer_id}: ${row['TotalSpent']:,.2f} ({int(row['OrderCount'])} orders)")

# ============================================================================
# 3. TIME SERIES ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("3. TIME SERIES ANALYSIS")
print("=" * 80)

# Daily sales
daily_sales = df.groupby('OrderDate')['TotalAmount'].sum()
print(f"\nDaily Sales Statistics:")
print(f"  Average Daily Revenue: ${daily_sales.mean():,.2f}")
print(f"  Highest Daily Revenue: ${daily_sales.max():,.2f} on {daily_sales.idxmax().date()}")
print(f"  Lowest Daily Revenue: ${daily_sales.min():,.2f} on {daily_sales.idxmin().date()}")

# Monthly trends
df['YearMonth'] = df['OrderDate'].dt.to_period('M')
monthly_sales = df.groupby('YearMonth')['TotalAmount'].agg(['sum', 'count', 'mean'])
monthly_sales.columns = ['Revenue', 'Orders', 'Avg Order']
print(f"\nMonthly Sales Trend:")
print(monthly_sales)

# Day of week analysis
df['DayOfWeek'] = df['OrderDate'].dt.day_name()
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
dow_sales = df.groupby('DayOfWeek')['TotalAmount'].agg(['sum', 'count', 'mean'])
dow_sales = dow_sales.reindex(day_order)
print(f"\nSales by Day of Week:")
print(dow_sales)

# ============================================================================
# 4. GEOGRAPHIC ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("4. GEOGRAPHIC ANALYSIS")
print("=" * 80)

city_stats = df.groupby('City').agg({
    'OrderID': 'count',
    'TotalAmount': 'sum',
    'CustomerID': 'nunique'
}).rename(columns={'OrderID': 'Orders', 'TotalAmount': 'Revenue', 'CustomerID': 'Customers'})
city_stats = city_stats.sort_values('Revenue', ascending=False)

print(f"\nTop 10 Cities by Revenue:")
for i, (city, row) in enumerate(city_stats.head(10).iterrows(), 1):
    print(f"  {i}. {city}: ${row['Revenue']:,.2f} ({int(row['Orders'])} orders, {int(row['Customers'])} customers)")

# ============================================================================
# 5. PAYMENT METHOD ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("5. PAYMENT METHOD ANALYSIS")
print("=" * 80)

payment_stats = df.groupby('PaymentMethod').agg({
    'OrderID': 'count',
    'TotalAmount': ['sum', 'mean']
})
payment_stats.columns = ['Orders', 'Total Revenue', 'Avg Order Value']
payment_stats['Percentage'] = (payment_stats['Orders'] / len(df) * 100).round(2)
payment_stats = payment_stats.sort_values('Total Revenue', ascending=False)

print(f"\nPayment Method Statistics:")
print(payment_stats)

# ============================================================================
# 6. PRODUCT ANALYSIS
# ============================================================================
print("\n" + "=" * 80)
print("6. PRODUCT ANALYSIS")
print("=" * 80)

# Quantity analysis
print(f"\nQuantity Distribution:")
quantity_dist = df['Quantity'].value_counts().sort_index()
for qty, count in quantity_dist.items():
    pct = (count / len(df) * 100)
    print(f"  {qty} item(s): {count:,} orders ({pct:.1f}%)")

# Price analysis by category
print(f"\nAverage Price by Category:")
avg_price = df.groupby('ProductCategory')['Price'].mean().sort_values(ascending=False)
for category, price in avg_price.items():
    print(f"  {category}: ${price:.2f}")

# ============================================================================
# 7. CUSTOMER BEHAVIOR INSIGHTS
# ============================================================================
print("\n" + "=" * 80)
print("7. CUSTOMER BEHAVIOR INSIGHTS")
print("=" * 80)

# Repeat customer analysis
repeat_customers = customer_stats[customer_stats['OrderCount'] > 1]
repeat_rate = (len(repeat_customers) / len(customer_stats) * 100)

print(f"\nRepeat Customer Metrics:")
print(f"  Repeat Customer Rate: {repeat_rate:.1f}%")
print(f"  Repeat Customers: {len(repeat_customers):,}")
print(f"  One-time Customers: {len(customer_stats) - len(repeat_customers):,}")

# Revenue from repeat vs new
repeat_revenue = repeat_customers['TotalSpent'].sum()
total_customer_revenue = customer_stats['TotalSpent'].sum()
repeat_revenue_pct = (repeat_revenue / total_customer_revenue * 100)

print(f"\nRevenue Distribution:")
print(f"  Revenue from Repeat Customers: ${repeat_revenue:,.2f} ({repeat_revenue_pct:.1f}%)")
print(f"  Revenue from One-time Customers: ${total_customer_revenue - repeat_revenue:,.2f} ({100-repeat_revenue_pct:.1f}%)")

# ============================================================================
# 8. SUMMARY & KEY INSIGHTS
# ============================================================================
print("\n" + "=" * 80)
print("8. KEY INSIGHTS & RECOMMENDATIONS")
print("=" * 80)

print(f"\n📊 BUSINESS INSIGHTS:")
print(f"\n1. Customer Loyalty:")
print(f"   - {repeat_rate:.1f}% of customers are repeat buyers")
print(f"   - Repeat customers generate {repeat_revenue_pct:.1f}% of revenue")
print(f"   - Focus on retention strategies for existing customers")

top_category = category_revenue.index[0]
top_category_rev = category_revenue.iloc[0]['Total Revenue']
print(f"\n2. Product Performance:")
print(f"   - {top_category} is the top category (${top_category_rev:,.2f})")
print(f"   - {len(df['ProductName'].unique())} unique products across {len(df['ProductCategory'].unique())} categories")

top_payment = payment_stats.index[0]
top_payment_pct = payment_stats.iloc[0]['Percentage']
print(f"\n3. Payment Preferences:")
print(f"   - {top_payment} is preferred by {top_payment_pct:.1f}% of customers")
print(f"   - Consider optimizing checkout for popular payment methods")

print(f"\n4. Growth Opportunities:")
print(f"   - Average order value is ${avg_order_value:.2f}")
print(f"   - Consider upselling and cross-selling strategies")
print(f"   - Target one-time customers with retention campaigns")

print(f"\n" + "=" * 80)
print("ANALYSIS COMPLETE")
print("=" * 80)
print(f"\n✓ Full analysis report generated")
print(f"✓ For visualizations, check the notebooks/ folder")
