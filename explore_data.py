"""
Load and explore the e-commerce dataset
"""

import pandas as pd
import numpy as np

# Load the dataset
print("=" * 70)
print("LOADING E-COMMERCE DATASET")
print("=" * 70)

df = pd.read_csv('data/ecommerce_data.csv')

print(f"\n✓ Dataset loaded successfully!")
print(f"  File: data/ecommerce_data.csv")
print(f"  Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")

# Display first 10 rows
print("\n" + "=" * 70)
print("FIRST 10 ROWS")
print("=" * 70)
print(df.head(10))

# Dataset info
print("\n" + "=" * 70)
print("DATASET INFO")
print("=" * 70)
df.info()

# Summary statistics
print("\n" + "=" * 70)
print("SUMMARY STATISTICS")
print("=" * 70)
print(df.describe())

# Additional insights
print("\n" + "=" * 70)
print("ADDITIONAL INSIGHTS")
print("=" * 70)

print(f"\nUnique Values:")
print(f"  - Unique Orders: {df['OrderID'].nunique():,}")
print(f"  - Unique Customers: {df['CustomerID'].nunique():,}")
print(f"  - Product Categories: {df['ProductCategory'].nunique()}")
print(f"  - Unique Products: {df['ProductName'].nunique()}")
print(f"  - Cities: {df['City'].nunique()}")
print(f"  - Payment Methods: {df['PaymentMethod'].nunique()}")

print(f"\nDate Range:")
print(f"  - First Order: {df['OrderDate'].min()}")
print(f"  - Last Order: {df['OrderDate'].max()}")

print(f"\nRevenue Metrics:")
df['TotalAmount'] = df['Price'] * df['Quantity']
print(f"  - Total Revenue: ${df['TotalAmount'].sum():,.2f}")
print(f"  - Average Order Value: ${df['TotalAmount'].mean():.2f}")
print(f"  - Median Order Value: ${df['TotalAmount'].median():.2f}")
print(f"  - Max Order Value: ${df['TotalAmount'].max():.2f}")

print(f"\nTop 5 Product Categories by Order Count:")
print(df['ProductCategory'].value_counts().head())

print(f"\nTop 5 Payment Methods:")
print(df['PaymentMethod'].value_counts())

print(f"\nTop 5 Cities by Order Count:")
print(df['City'].value_counts().head())

print("\n" + "=" * 70)
print("EXPLORATION COMPLETE")
print("=" * 70)
