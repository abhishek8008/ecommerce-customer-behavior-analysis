"""
Generate sample e-commerce dataset
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Define data parameters
n_rows = 1000
n_customers = 250  # Multiple orders per customer

# Product categories and products
products_dict = {
    'Electronics': [
        ('Wireless Headphones', 45.99),
        ('Smartphone Case', 12.99),
        ('USB-C Cable', 8.99),
        ('Power Bank', 29.99),
        ('Bluetooth Speaker', 39.99),
        ('Smart Watch', 199.99),
        ('Laptop Stand', 34.99),
        ('Webcam', 79.99)
    ],
    'Clothing': [
        ('Cotton T-Shirt', 19.99),
        ('Denim Jeans', 49.99),
        ('Running Shoes', 89.99),
        ('Hoodie', 39.99),
        ('Sneakers', 75.99),
        ('Winter Jacket', 129.99),
        ('Baseball Cap', 24.99),
        ('Socks Pack', 14.99)
    ],
    'Home & Kitchen': [
        ('Coffee Maker', 79.99),
        ('Blender', 59.99),
        ('Non-Stick Pan', 34.99),
        ('Kitchen Knife Set', 49.99),
        ('Food Storage Set', 24.99),
        ('Dish Rack', 19.99),
        ('Cutting Board', 16.99),
        ('Mixing Bowls', 29.99)
    ],
    'Books': [
        ('Business Strategy', 24.99),
        ('Python Programming', 34.99),
        ('Mystery Novel', 14.99),
        ('Cookbook', 29.99),
        ('Self-Help Guide', 19.99),
        ('Science Fiction', 16.99),
        ('Biography', 22.99),
        ('Graphic Novel', 18.99)
    ],
    'Sports & Outdoors': [
        ('Yoga Mat', 29.99),
        ('Dumbbell Set', 89.99),
        ('Camping Tent', 149.99),
        ('Water Bottle', 12.99),
        ('Resistance Bands', 19.99),
        ('Hiking Backpack', 79.99),
        ('Jump Rope', 9.99),
        ('Foam Roller', 24.99)
    ],
    'Beauty & Personal Care': [
        ('Face Moisturizer', 34.99),
        ('Shampoo & Conditioner', 24.99),
        ('Electric Toothbrush', 49.99),
        ('Perfume', 59.99),
        ('Makeup Brushes', 29.99),
        ('Hair Dryer', 44.99),
        ('Nail Care Kit', 19.99),
        ('Sunscreen SPF 50', 16.99)
    ],
    'Toys & Games': [
        ('Board Game', 34.99),
        ('LEGO Set', 49.99),
        ('Action Figure', 24.99),
        ('Puzzle 1000pc', 19.99),
        ('RC Car', 79.99),
        ('Building Blocks', 29.99),
        ('Card Game', 14.99),
        ('Educational Toy', 39.99)
    ],
    'Office Supplies': [
        ('Notebook Pack', 12.99),
        ('Pen Set', 8.99),
        ('Desk Organizer', 24.99),
        ('Stapler', 9.99),
        ('File Folders', 14.99),
        ('Whiteboard', 34.99),
        ('Calculator', 19.99),
        ('Paper Clips Set', 6.99)
    ]
}

# Cities
cities = [
    'New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix',
    'Philadelphia', 'San Antonio', 'San Diego', 'Dallas', 'San Jose',
    'Austin', 'Jacksonville', 'Fort Worth', 'Columbus', 'Indianapolis',
    'Charlotte', 'San Francisco', 'Seattle', 'Denver', 'Boston',
    'Miami', 'Atlanta', 'Portland', 'Las Vegas', 'Detroit'
]

# Payment methods
payment_methods = [
    'Credit Card', 'Debit Card', 'PayPal', 
    'Apple Pay', 'Google Pay', 'Gift Card'
]

# Payment method weights (realistic distribution)
payment_weights = [0.35, 0.25, 0.20, 0.10, 0.08, 0.02]

# Generate data
data = []

# Start date: 1 year ago from March 2026
start_date = datetime(2025, 3, 1)
end_date = datetime(2026, 3, 6)
date_range = (end_date - start_date).days

for i in range(1, n_rows + 1):
    # Order ID
    order_id = f'ORD{str(i).zfill(6)}'
    
    # Customer ID (some customers have multiple orders)
    customer_id = f'CUST{str(random.randint(1, n_customers)).zfill(5)}'
    
    # Order Date (weighted towards recent dates)
    # Use beta distribution to make recent dates more likely
    days_offset = int(np.random.beta(2, 5) * date_range)
    order_date = start_date + timedelta(days=days_offset)
    order_date_str = order_date.strftime('%Y-%m-%d')
    
    # Product Category and Product
    category = random.choice(list(products_dict.keys()))
    product_name, base_price = random.choice(products_dict[category])
    
    # Quantity (most orders are 1-2 items, occasionally more)
    quantity = np.random.choice([1, 2, 3, 4, 5], p=[0.50, 0.30, 0.12, 0.05, 0.03])
    
    # Price (add some variation to base price, ±10%)
    price = round(base_price * random.uniform(0.90, 1.10), 2)
    
    # City
    city = random.choice(cities)
    
    # Payment Method
    payment_method = random.choices(payment_methods, weights=payment_weights)[0]
    
    # Add row
    data.append({
        'OrderID': order_id,
        'CustomerID': customer_id,
        'OrderDate': order_date_str,
        'ProductCategory': category,
        'ProductName': product_name,
        'Quantity': quantity,
        'Price': price,
        'City': city,
        'PaymentMethod': payment_method
    })

# Create DataFrame
df = pd.DataFrame(data)

# Sort by OrderDate
df = df.sort_values('OrderDate').reset_index(drop=True)

# Regenerate OrderIDs to be sequential after sorting
df['OrderID'] = [f'ORD{str(i+1).zfill(6)}' for i in range(len(df))]

# Save to CSV
output_path = 'data/raw/ecommerce_sample_data.csv'
df.to_csv(output_path, index=False)

print(f"✓ Generated {len(df):,} rows of sample e-commerce data")
print(f"✓ Saved to: {output_path}")
print(f"\nDataset Summary:")
print(f"  - Date Range: {df['OrderDate'].min()} to {df['OrderDate'].max()}")
print(f"  - Unique Customers: {df['CustomerID'].nunique():,}")
print(f"  - Product Categories: {df['ProductCategory'].nunique()}")
print(f"  - Cities: {df['City'].nunique()}")
print(f"  - Total Revenue: ${(df['Price'] * df['Quantity']).sum():,.2f}")
print(f"\nFirst few rows:")
print(df.head(10))
print(f"\nData types:")
print(df.dtypes)
