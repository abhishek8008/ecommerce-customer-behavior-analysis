"""
Analyze Revenue by Product Category
"""

import pandas as pd

print("=" * 80)
print("REVENUE ANALYSIS BY PRODUCT CATEGORY")
print("=" * 80)

# Load the dataset
df = pd.read_csv('data/ecommerce_data.csv')
print(f"\n✓ Dataset loaded: {len(df):,} transactions")

# Group by ProductCategory and analyze revenue
print("\n" + "=" * 80)
print("REVENUE BY CATEGORY (Sorted by Highest Revenue)")
print("=" * 80)

category_revenue = df.groupby('ProductCategory').agg({
    'Revenue': ['sum', 'mean', 'count'],
    'Quantity': 'sum'
}).round(2)

# Flatten column names
category_revenue.columns = ['Total Revenue', 'Avg Order Value', 'Total Orders', 'Total Items']

# Sort by Total Revenue (descending)
category_revenue = category_revenue.sort_values('Total Revenue', ascending=False)

# Add percentage of total revenue
total_revenue = df['Revenue'].sum()
category_revenue['% of Total Revenue'] = (category_revenue['Total Revenue'] / total_revenue * 100).round(2)

# Display results
print(f"\n{category_revenue}")

# Detailed breakdown
print("\n" + "=" * 80)
print("DETAILED BREAKDOWN")
print("=" * 80)

for i, (category, row) in enumerate(category_revenue.iterrows(), 1):
    print(f"\n{i}. {category}")
    print(f"   Total Revenue:        ${row['Total Revenue']:,.2f}")
    print(f"   % of Total Revenue:   {row['% of Total Revenue']:.2f}%")
    print(f"   Total Orders:         {int(row['Total Orders']):,}")
    print(f"   Total Items Sold:     {int(row['Total Items']):,}")
    print(f"   Avg Order Value:      ${row['Avg Order Value']:.2f}")

# Summary insights
print("\n" + "=" * 80)
print("KEY INSIGHTS")
print("=" * 80)

top_category = category_revenue.index[0]
top_revenue = category_revenue.iloc[0]['Total Revenue']
top_percentage = category_revenue.iloc[0]['% of Total Revenue']

bottom_category = category_revenue.index[-1]
bottom_revenue = category_revenue.iloc[-1]['Total Revenue']
bottom_percentage = category_revenue.iloc[-1]['% of Total Revenue']

highest_aov_idx = category_revenue['Avg Order Value'].idxmax()
highest_aov = category_revenue.loc[highest_aov_idx, 'Avg Order Value']

most_orders_idx = category_revenue['Total Orders'].idxmax()
most_orders = category_revenue.loc[most_orders_idx, 'Total Orders']

print(f"\n🏆 Top Revenue Category:")
print(f"   {top_category}: ${top_revenue:,.2f} ({top_percentage:.2f}% of total)")

print(f"\n📉 Lowest Revenue Category:")
print(f"   {bottom_category}: ${bottom_revenue:,.2f} ({bottom_percentage:.2f}% of total)")

print(f"\n💰 Highest Average Order Value:")
print(f"   {highest_aov_idx}: ${highest_aov:.2f}")

print(f"\n📦 Most Orders:")
print(f"   {most_orders_idx}: {int(most_orders):,} orders")

# Visual representation
print("\n" + "=" * 80)
print("REVENUE DISTRIBUTION (Bar Chart)")
print("=" * 80)

max_bar_length = 50
max_revenue = category_revenue['Total Revenue'].max()

print()
for category, row in category_revenue.iterrows():
    revenue = row['Total Revenue']
    percentage = row['% of Total Revenue']
    bar_length = int((revenue / max_revenue) * max_bar_length)
    bar = '█' * bar_length
    print(f"{category:25} {bar} ${revenue:>10,.2f} ({percentage:>5.2f}%)")

print("\n" + "=" * 80)
print("✅ CATEGORY ANALYSIS COMPLETE!")
print("=" * 80)
