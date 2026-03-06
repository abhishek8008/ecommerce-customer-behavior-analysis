"""
Calculate Total Revenue by City
Display Top 10 Cities with Highest Revenue
"""

import pandas as pd

print("=" * 80)
print("REVENUE ANALYSIS BY CITY")
print("=" * 80)

# Load the dataset
df = pd.read_csv('data/ecommerce_data.csv')
print(f"\n✓ Dataset loaded: {len(df):,} transactions")
print(f"✓ Total cities: {df['City'].nunique()}")

# Calculate revenue by city
print("\n" + "=" * 80)
print("TOP 10 CITIES BY REVENUE")
print("=" * 80)

city_revenue = df.groupby('City').agg({
    'Revenue': 'sum',
    'OrderID': 'count',
    'CustomerID': 'nunique'
}).round(2)

# Rename columns for clarity
city_revenue.columns = ['Total Revenue', 'Total Orders', 'Unique Customers']

# Sort by Total Revenue (descending) and get top 10
city_revenue = city_revenue.sort_values('Total Revenue', ascending=False)
top_10_cities = city_revenue.head(10)

# Calculate additional metrics
total_revenue = df['Revenue'].sum()
top_10_cities['% of Total Revenue'] = (top_10_cities['Total Revenue'] / total_revenue * 100).round(2)
top_10_cities['Avg Revenue per Order'] = (top_10_cities['Total Revenue'] / top_10_cities['Total Orders']).round(2)

# Display top 10 cities
print(f"\n{top_10_cities}")

# Detailed breakdown
print("\n" + "=" * 80)
print("DETAILED BREAKDOWN - TOP 10 CITIES")
print("=" * 80)

for i, (city, row) in enumerate(top_10_cities.iterrows(), 1):
    print(f"\n{i}. {city}")
    print(f"   Total Revenue:           ${row['Total Revenue']:,.2f}")
    print(f"   % of Total Revenue:      {row['% of Total Revenue']:.2f}%")
    print(f"   Total Orders:            {int(row['Total Orders']):,}")
    print(f"   Unique Customers:        {int(row['Unique Customers'])}")
    print(f"   Avg Revenue per Order:   ${row['Avg Revenue per Order']:.2f}")

# Key insights
print("\n" + "=" * 80)
print("KEY INSIGHTS")
print("=" * 80)

# Top city
top_city = top_10_cities.index[0]
top_city_revenue = top_10_cities.iloc[0]['Total Revenue']
top_city_pct = top_10_cities.iloc[0]['% of Total Revenue']

print(f"\n🏆 #1 Revenue City:")
print(f"   {top_city}: ${top_city_revenue:,.2f} ({top_city_pct:.2f}% of total)")

# Top 10 contribution
top_10_revenue = top_10_cities['Total Revenue'].sum()
top_10_pct = (top_10_revenue / total_revenue * 100)
print(f"\n📊 Top 10 Cities Contribution:")
print(f"   Combined Revenue: ${top_10_revenue:,.2f}")
print(f"   % of Total Revenue: {top_10_pct:.2f}%")

# Highest average revenue per order
highest_avg_city = top_10_cities['Avg Revenue per Order'].idxmax()
highest_avg = top_10_cities.loc[highest_avg_city, 'Avg Revenue per Order']
print(f"\n💰 Highest Avg Revenue per Order (Top 10):")
print(f"   {highest_avg_city}: ${highest_avg:.2f}")

# Most orders
most_orders_city = top_10_cities['Total Orders'].idxmax()
most_orders = top_10_cities.loc[most_orders_city, 'Total Orders']
print(f"\n📦 Most Orders (Top 10):")
print(f"   {most_orders_city}: {int(most_orders):,} orders")

# Visual representation
print("\n" + "=" * 80)
print("REVENUE DISTRIBUTION - TOP 10 CITIES")
print("=" * 80)

max_bar_length = 50
max_revenue = top_10_cities['Total Revenue'].max()

print()
for city, row in top_10_cities.iterrows():
    revenue = row['Total Revenue']
    percentage = row['% of Total Revenue']
    bar_length = int((revenue / max_revenue) * max_bar_length)
    bar = '█' * bar_length
    print(f"{city:20} {bar} ${revenue:>9,.2f} ({percentage:>5.2f}%)")

# All cities summary
print("\n" + "=" * 80)
print("ALL CITIES SUMMARY")
print("=" * 80)

print(f"\nTotal Cities: {len(city_revenue)}")
print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"\nRevenue Distribution:")
print(f"  Top 5 Cities:    ${city_revenue.head(5)['Total Revenue'].sum():>10,.2f} ({city_revenue.head(5)['Total Revenue'].sum()/total_revenue*100:>5.2f}%)")
print(f"  Top 10 Cities:   ${top_10_revenue:>10,.2f} ({top_10_pct:>5.2f}%)")
print(f"  Other Cities:    ${total_revenue - top_10_revenue:>10,.2f} ({(total_revenue - top_10_revenue)/total_revenue*100:>5.2f}%)")

print("\n" + "=" * 80)
print("✅ CITY REVENUE ANALYSIS COMPLETE!")
print("=" * 80)
