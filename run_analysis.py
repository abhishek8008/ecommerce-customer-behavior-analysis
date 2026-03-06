#!/usr/bin/env python3
"""
E-Commerce Customer Behavior Analysis - Full Analysis Pipeline
Executes all analysis steps and generates outputs
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sys

# Set up output directory
output_dir = 'outputs/figures'
os.makedirs(output_dir, exist_ok=True)

print("=" * 80)
print("E-COMMERCE CUSTOMER BEHAVIOR ANALYSIS - EXECUTION STARTED".center(80))
print("=" * 80)

# ============================================================================
# STEP 1: Load and Prepare Data
# ============================================================================
print("\n📂 STEP 1: Loading Data...")
try:
    df = pd.read_csv('data/ecommerce_data_with_revenue.csv')
    print(f"✓ Data loaded successfully: {df.shape[0]} rows, {df.shape[1]} columns")
except Exception as e:
    print(f"✗ Error loading data: {e}")
    sys.exit(1)

# ============================================================================
# STEP 2: Prepare Monthly Revenue Data
# ============================================================================
print("\n📅 STEP 2: Calculating Monthly Revenue Trends...")
df['OrderDate'] = pd.to_datetime(df['OrderDate'])
df['year_month'] = df['OrderDate'].dt.to_period('M')

monthly_revenue = df.groupby('year_month').agg({
    'Revenue': 'sum',
    'OrderID': 'count'
}).reset_index()

monthly_revenue.columns = ['year_month', 'total_revenue', 'transaction_count']
monthly_revenue['date'] = monthly_revenue['year_month'].dt.to_timestamp()
monthly_revenue['avg_transaction_value'] = (
    monthly_revenue['total_revenue'] / monthly_revenue['transaction_count']
).round(2)
monthly_revenue = monthly_revenue.sort_values('date')
print(f"✓ Monthly trends calculated for {len(monthly_revenue)} months")

# ============================================================================
# STEP 3: Chart 1 - Revenue by Product Category
# ============================================================================
print("\n📊 STEP 3: Creating Revenue by Category Chart...")
plt.style.use('seaborn-v0_8-darkgrid')
category_revenue = df.groupby('ProductCategory')['Revenue'].sum().sort_values(ascending=False)

plt.figure(figsize=(12, 6))
bars = plt.bar(category_revenue.index, category_revenue.values, color='steelblue', edgecolor='navy', alpha=0.7)

plt.xlabel('Product Category', fontsize=12, fontweight='bold')
plt.ylabel('Total Revenue ($)', fontsize=12, fontweight='bold')
plt.title('Total Revenue by Product Category', fontsize=14, fontweight='bold', pad=20)
plt.xticks(rotation=45, ha='right')

for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'${height:,.0f}',
             ha='center', va='bottom', fontsize=10)

plt.grid(axis='y', alpha=0.3, linestyle='--')
plt.tight_layout()

chart_path = os.path.join(output_dir, 'revenue_by_category.png')
plt.savefig(chart_path, dpi=300, bbox_inches='tight')
print(f"✓ Chart saved: {chart_path}")
plt.close()

# ============================================================================
# STEP 4: Chart 2 - Monthly Revenue Trends
# ============================================================================
print("\n📈 STEP 4: Creating Monthly Revenue Trends Chart...")
plt.figure(figsize=(14, 7))

plt.plot(monthly_revenue['date'], monthly_revenue['total_revenue'], 
         marker='o', linewidth=2.5, markersize=8, color='#2E86AB', label='Total Revenue')

plt.xlabel('Month', fontsize=12, fontweight='bold')
plt.ylabel('Total Revenue ($)', fontsize=12, fontweight='bold')
plt.title('Monthly Revenue Trends', fontsize=14, fontweight='bold', pad=20)
plt.xticks(rotation=45, ha='right')
plt.grid(True, alpha=0.3, linestyle='--')

for idx, row in monthly_revenue.iterrows():
    plt.text(row['date'], row['total_revenue'], f"${row['total_revenue']:,.0f}",
             ha='center', va='bottom', fontsize=9, fontweight='bold')

plt.legend(fontsize=11, loc='best')
plt.tight_layout()

chart_path = os.path.join(output_dir, 'monthly_revenue_trends.png')
plt.savefig(chart_path, dpi=300, bbox_inches='tight')
print(f"✓ Chart saved: {chart_path}")
plt.close()

# ============================================================================
# STEP 5: Chart 3 - Top 10 Cities by Revenue
# ============================================================================
print("\n🏙️  STEP 5: Creating Top 10 Cities Chart...")
city_revenue = df.groupby('City')['Revenue'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 7))
ax = sns.barplot(x=city_revenue.values, y=city_revenue.index, palette='viridis', orient='h')

plt.xlabel('Total Revenue ($)', fontsize=12, fontweight='bold')
plt.ylabel('City', fontsize=12, fontweight='bold')
plt.title('Top 10 Cities by Total Revenue', fontsize=14, fontweight='bold', pad=20)

for i, (city, value) in enumerate(city_revenue.items()):
    ax.text(value, i, f' ${value:,.0f}', va='center', fontsize=10, fontweight='bold')

plt.grid(axis='x', alpha=0.3, linestyle='--')
plt.tight_layout()

chart_path = os.path.join(output_dir, 'top_10_cities_revenue.png')
plt.savefig(chart_path, dpi=300, bbox_inches='tight')
print(f"✓ Chart saved: {chart_path}")
plt.close()

# ============================================================================
# STEP 6: Chart 4 - Payment Methods Distribution
# ============================================================================
print("\n💳 STEP 6: Creating Payment Methods Distribution Chart...")
payment_methods = df['PaymentMethod'].value_counts()

plt.figure(figsize=(10, 8))
colors = sns.color_palette('Set2', len(payment_methods))
wedges, texts, autotexts = plt.pie(payment_methods.values, 
                                     labels=payment_methods.index,
                                     autopct='%1.1f%%',
                                     colors=colors,
                                     startangle=90,
                                     textprops={'fontsize': 11, 'weight': 'bold'})

plt.title('Payment Methods Distribution', fontsize=14, fontweight='bold', pad=20)

for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontsize(10)
    autotext.set_weight('bold')

plt.axis('equal')

legend_labels = [f'{method}: {count} transactions' for method, count in payment_methods.items()]
plt.legend(legend_labels, loc='center left', bbox_to_anchor=(1, 0, 0.5, 1), fontsize=10)
plt.tight_layout()

chart_path = os.path.join(output_dir, 'payment_methods_distribution.png')
plt.savefig(chart_path, dpi=300, bbox_inches='tight')
print(f"✓ Chart saved: {chart_path}")
plt.close()

# ============================================================================
# STEP 7: Save Cleaned Dataset
# ============================================================================
print("\n💾 STEP 7: Saving Cleaned Dataset...")
output_path = 'data/clean_ecommerce_data.csv'
df.to_csv(output_path, index=False)
file_size = os.path.getsize(output_path) / 1024
print(f"✓ Cleaned dataset saved: {output_path} ({file_size:.2f} KB)")

# ============================================================================
# STEP 8: Generate Business Insights
# ============================================================================
print("\n" + "=" * 80)
print("BUSINESS INSIGHTS - ECOMMERCE ANALYSIS".center(80))
print("=" * 80)

print("\n📊 TOP PRODUCT CATEGORIES:")
top_categories = df.groupby('ProductCategory')['Revenue'].sum().sort_values(ascending=False).head(5)
for idx, (category, revenue) in enumerate(top_categories.items(), 1):
    percentage = (revenue / df['Revenue'].sum()) * 100
    print(f"  • {category}: ${revenue:,.0f} ({percentage:.1f}% of total revenue)")

print("\n🏙️  TOP REVENUE GENERATING CITIES:")
top_cities = df.groupby('City')['Revenue'].sum().sort_values(ascending=False).head(5)
for idx, (city, revenue) in enumerate(top_cities.items(), 1):
    percentage = (revenue / df['Revenue'].sum()) * 100
    print(f"  • {city}: ${revenue:,.0f} ({percentage:.1f}% of total revenue)")

print("\n💎 TOP 5 HIGH-VALUE CUSTOMERS:")
top_customers = df.groupby('CustomerID')['Revenue'].sum().sort_values(ascending=False).head(5)
for idx, (cust_id, revenue) in enumerate(top_customers.items(), 1):
    print(f"  • Customer {cust_id}: ${revenue:,.0f}")

print("\n📈 MONTHLY REVENUE TRENDS:")
first_month = monthly_revenue.iloc[0]
last_month = monthly_revenue.iloc[-1]
avg_monthly = monthly_revenue['total_revenue'].mean()
growth = ((last_month['total_revenue'] - first_month['total_revenue']) / first_month['total_revenue']) * 100

print(f"  • Total months analyzed: {len(monthly_revenue)}")
print(f"  • Average monthly revenue: ${avg_monthly:,.0f}")
print(f"  • Peak month: {last_month['year_month']} (${last_month['total_revenue']:,.0f})" if last_month['total_revenue'] > first_month['total_revenue'] else f"  • Peak month: {first_month['year_month']} (${first_month['total_revenue']:,.0f})")
print(f"  • Monthly growth rate: {growth:+.1f}%")

print("\n📋 KEY METRICS:")
total_revenue = df['Revenue'].sum()
total_customers = df['CustomerID'].nunique()
total_transactions = len(df)
avg_transaction = df['Revenue'].mean()
avg_customer_value = total_revenue / total_customers

print(f"  • Total Revenue: ${total_revenue:,.0f}")
print(f"  • Total Unique Customers: {total_customers:,}")
print(f"  • Total Transactions: {total_transactions:,}")
print(f"  • Average Transaction Value: ${avg_transaction:,.2f}")
print(f"  • Average Customer Lifetime Value: ${avg_customer_value:,.2f}")

print("\n" + "=" * 80)
print("ANALYSIS COMPLETED SUCCESSFULLY".center(80))
print("=" * 80)

print("\n📂 Output Files Generated:")
print(f"  ✓ {os.path.join(output_dir, 'revenue_by_category.png')}")
print(f"  ✓ {os.path.join(output_dir, 'monthly_revenue_trends.png')}")
print(f"  ✓ {os.path.join(output_dir, 'top_10_cities_revenue.png')}")
print(f"  ✓ {os.path.join(output_dir, 'payment_methods_distribution.png')}")
print(f"  ✓ {output_path}")

print("\n✅ Project execution completed!")
