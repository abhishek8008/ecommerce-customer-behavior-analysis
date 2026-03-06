"""
E-Commerce Data Cleaning Script
Clean and standardize the e-commerce dataset
"""

import pandas as pd
import numpy as np
from datetime import datetime

print("=" * 80)
print("E-COMMERCE DATA CLEANING")
print("=" * 80)

# Load the raw data
print("\n📥 Loading raw data...")
df = pd.read_csv('data/ecommerce_data.csv')
print(f"✓ Loaded {len(df):,} rows and {len(df.columns)} columns")

# Store initial stats
initial_rows = len(df)
initial_cols = len(df.columns)

print("\n" + "=" * 80)
print("STEP 1: REMOVE DUPLICATE ROWS")
print("=" * 80)

# Check for duplicates
duplicates_before = df.duplicated().sum()
print(f"\nDuplicates found: {duplicates_before:,}")

if duplicates_before > 0:
    # Remove duplicates
    df = df.drop_duplicates()
    print(f"✓ Removed {duplicates_before:,} duplicate rows")
    print(f"  Remaining rows: {len(df):,}")
else:
    print("✓ No duplicates found - data is clean!")

print("\n" + "=" * 80)
print("STEP 2: HANDLE MISSING VALUES")
print("=" * 80)

# Check for missing values
missing_values = df.isnull().sum()
total_missing = missing_values.sum()

print(f"\nMissing values by column:")
if total_missing > 0:
    for col, count in missing_values.items():
        if count > 0:
            pct = (count / len(df)) * 100
            print(f"  {col}: {count:,} ({pct:.2f}%)")
    
    # Handle missing values based on column type
    for col in df.columns:
        if df[col].isnull().any():
            if df[col].dtype in ['float64', 'int64']:
                # Fill numeric columns with median
                df[col].fillna(df[col].median(), inplace=True)
                print(f"✓ Filled {col} with median value")
            else:
                # Fill categorical columns with mode or 'Unknown'
                mode_value = df[col].mode()[0] if not df[col].mode().empty else 'Unknown'
                df[col].fillna(mode_value, inplace=True)
                print(f"✓ Filled {col} with '{mode_value}'")
    
    print(f"\n✓ All missing values handled")
else:
    print("✓ No missing values found - data is complete!")

print("\n" + "=" * 80)
print("STEP 3: CONVERT ORDERDATE TO DATETIME FORMAT")
print("=" * 80)

# Check current data type
print(f"\nCurrent OrderDate dtype: {df['OrderDate'].dtype}")

# Convert to datetime
try:
    df['OrderDate'] = pd.to_datetime(df['OrderDate'], errors='coerce')
    
    # Check for any conversion failures
    invalid_dates = df['OrderDate'].isnull().sum()
    if invalid_dates > 0:
        print(f"⚠ Warning: {invalid_dates} dates could not be converted")
    else:
        print(f"✓ Successfully converted OrderDate to datetime")
        print(f"  Date range: {df['OrderDate'].min().date()} to {df['OrderDate'].max().date()}")
        
    # Extract useful date components
    df['Year'] = df['OrderDate'].dt.year
    df['Month'] = df['OrderDate'].dt.month
    df['Day'] = df['OrderDate'].dt.day
    df['DayOfWeek'] = df['OrderDate'].dt.day_name()
    df['Quarter'] = df['OrderDate'].dt.quarter
    
    print(f"✓ Added date components: Year, Month, Day, DayOfWeek, Quarter")
    
except Exception as e:
    print(f"✗ Error converting dates: {e}")

print("\n" + "=" * 80)
print("STEP 4: STANDARDIZE TEXT FIELDS")
print("=" * 80)

text_columns = ['ProductCategory', 'City', 'ProductName', 'PaymentMethod', 'CustomerID', 'OrderID']

print(f"\nStandardizing text fields...")

for col in text_columns:
    if col in df.columns:
        # Store original sample for comparison
        original_sample = df[col].iloc[0] if len(df) > 0 else None
        
        # Remove leading/trailing whitespace
        df[col] = df[col].astype(str).str.strip()
        
        # Standardize specific columns
        if col in ['ProductCategory', 'City', 'ProductName', 'PaymentMethod', 'DayOfWeek']:
            # Title case for proper nouns
            df[col] = df[col].str.title()
            
            # Fix common inconsistencies for ProductCategory
            if col == 'ProductCategory':
                # Ensure consistent naming
                df[col] = df[col].str.replace('&', '&', regex=False)
                df[col] = df[col].str.replace('  ', ' ', regex=True)
            
            # Fix common city name issues
            if col == 'City':
                # Standardize common abbreviations
                replacements = {
                    'La': 'Los Angeles',
                    'Nyc': 'New York',
                    'Sf': 'San Francisco',
                    'Dc': 'Washington'
                }
                for abbr, full_name in replacements.items():
                    df[col] = df[col].replace(abbr, full_name)
        
        elif col in ['CustomerID', 'OrderID']:
            # Uppercase for IDs
            df[col] = df[col].str.upper()
        
        print(f"✓ Standardized {col}")
        if original_sample:
            new_sample = df[col].iloc[0]
            if original_sample != new_sample:
                print(f"  Example: '{original_sample}' → '{new_sample}'")

# Additional data quality checks
print("\n" + "=" * 80)
print("ADDITIONAL DATA QUALITY CHECKS")
print("=" * 80)

# Check for negative values in numeric columns
print(f"\nChecking for invalid values...")

if 'Quantity' in df.columns:
    invalid_qty = (df['Quantity'] <= 0).sum()
    if invalid_qty > 0:
        print(f"⚠ Found {invalid_qty} orders with quantity <= 0")
        df = df[df['Quantity'] > 0]
        print(f"✓ Removed invalid quantity rows")
    else:
        print(f"✓ All quantities are valid (> 0)")

if 'Price' in df.columns:
    invalid_price = (df['Price'] <= 0).sum()
    if invalid_price > 0:
        print(f"⚠ Found {invalid_price} orders with price <= 0")
        df = df[df['Price'] > 0]
        print(f"✓ Removed invalid price rows")
    else:
        print(f"✓ All prices are valid (> 0)")

# Check for outliers (optional warning)
if 'Price' in df.columns:
    q1 = df['Price'].quantile(0.25)
    q3 = df['Price'].quantile(0.75)
    iqr = q3 - q1
    outliers = ((df['Price'] < (q1 - 1.5 * iqr)) | (df['Price'] > (q3 + 1.5 * iqr))).sum()
    if outliers > 0:
        print(f"ℹ Info: {outliers} price outliers detected (not removed)")

# Add calculated fields
print("\n" + "=" * 80)
print("ADDING CALCULATED FIELDS")
print("=" * 80)

if 'Price' in df.columns and 'Quantity' in df.columns:
    df['TotalAmount'] = df['Price'] * df['Quantity']
    print(f"✓ Added TotalAmount (Price × Quantity)")

# Summary statistics
print("\n" + "=" * 80)
print("CLEANING SUMMARY")
print("=" * 80)

final_rows = len(df)
final_cols = len(df.columns)
rows_removed = initial_rows - final_rows
cols_added = final_cols - initial_cols

print(f"\nData Quality Report:")
print(f"  Initial rows: {initial_rows:,}")
print(f"  Final rows: {final_rows:,}")
print(f"  Rows removed: {rows_removed:,}")
print(f"  Initial columns: {initial_cols}")
print(f"  Final columns: {final_cols}")
print(f"  Columns added: {cols_added}")

print(f"\nData Types:")
print(df.dtypes)

print(f"\nUnique Values:")
for col in ['ProductCategory', 'City', 'PaymentMethod']:
    if col in df.columns:
        unique_count = df[col].nunique()
        print(f"  {col}: {unique_count} unique values")

# Save cleaned data
print("\n" + "=" * 80)
print("SAVING CLEANED DATA")
print("=" * 80)

# Save to processed folder
output_path = 'data/processed/ecommerce_cleaned.csv'
df.to_csv(output_path, index=False)
print(f"\n✓ Cleaned data saved to: {output_path}")
print(f"  Rows: {len(df):,}")
print(f"  Columns: {len(df.columns)}")

# Also save a summary report
summary_path = 'data/processed/cleaning_summary.txt'
with open(summary_path, 'w') as f:
    f.write("E-COMMERCE DATA CLEANING SUMMARY\n")
    f.write("=" * 80 + "\n\n")
    f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    f.write(f"Initial Dataset:\n")
    f.write(f"  Rows: {initial_rows:,}\n")
    f.write(f"  Columns: {initial_cols}\n\n")
    f.write(f"Final Dataset:\n")
    f.write(f"  Rows: {final_rows:,}\n")
    f.write(f"  Columns: {final_cols}\n\n")
    f.write(f"Changes:\n")
    f.write(f"  Duplicates removed: {duplicates_before:,}\n")
    f.write(f"  Missing values filled: {total_missing:,}\n")
    f.write(f"  Date columns converted: 1\n")
    f.write(f"  Text fields standardized: {len(text_columns)}\n")
    f.write(f"  New columns added: {cols_added}\n\n")
    f.write(f"Output file: {output_path}\n")

print(f"✓ Summary report saved to: {summary_path}")

# Display sample of cleaned data
print("\n" + "=" * 80)
print("SAMPLE OF CLEANED DATA")
print("=" * 80)
print(f"\nFirst 5 rows:")
print(df.head())

print("\n" + "=" * 80)
print("✅ DATA CLEANING COMPLETE!")
print("=" * 80)
print(f"\nCleaned data is ready for analysis!")
print(f"Location: {output_path}")
