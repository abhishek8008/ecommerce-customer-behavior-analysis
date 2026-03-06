"""
Add Revenue column to e-commerce dataset
"""

import pandas as pd

print("=" * 80)
print("ADDING REVENUE COLUMN")
print("=" * 80)

# Load the dataset
df = pd.read_csv('data/ecommerce_data.csv')
print(f"\n✓ Loaded dataset: {len(df):,} rows, {len(df.columns)} columns")
print(f"  Existing columns: {list(df.columns)}")

# Add Revenue column
df['Revenue'] = df['Quantity'] * df['Price']
print(f"\n✓ Added 'Revenue' column (Quantity × Price)")

# Display first few rows to verify
print("\n" + "=" * 80)
print("FIRST 10 ROWS WITH REVENUE COLUMN")
print("=" * 80)
print(df[['OrderID', 'ProductName', 'Quantity', 'Price', 'Revenue']].head(10))

# Display summary statistics for Revenue
print("\n" + "=" * 80)
print("REVENUE STATISTICS")
print("=" * 80)
print(f"\nTotal Revenue: ${df['Revenue'].sum():,.2f}")
print(f"Average Revenue per Order: ${df['Revenue'].mean():.2f}")
print(f"Median Revenue per Order: ${df['Revenue'].median():.2f}")
print(f"Min Revenue: ${df['Revenue'].min():.2f}")
print(f"Max Revenue: ${df['Revenue'].max():.2f}")

# Save updated dataset
output_path = 'data/ecommerce_data_with_revenue.csv'
df.to_csv(output_path, index=False)
print(f"\n✓ Updated dataset saved to: {output_path}")
print(f"  Total columns: {len(df.columns)}")

# Also update the original file
df.to_csv('data/ecommerce_data.csv', index=False)
print(f"✓ Original file updated: data/ecommerce_data.csv")

print("\n" + "=" * 80)
print("✅ REVENUE COLUMN ADDED SUCCESSFULLY!")
print("=" * 80)
