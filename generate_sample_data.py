import pandas as pd
import numpy as np
import json
import sqlite3
from datetime import datetime, timedelta

# Set random seed for reproducibility
np.random.seed(42)

# 1. Create sales_data.csv
dates = pd.date_range(start='2023-01-01', end='2023-12-31', freq='D')
sales_data = pd.DataFrame({
    'Date': np.random.choice(dates, 1000),
    'Product_ID': np.random.choice(['P001', 'P002', 'P003', 'P004', 'P005'], 1000),
    'Product_Name': np.random.choice(['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headphones'], 1000),
    'Category': np.random.choice(['Electronics', 'Accessories', 'Peripherals'], 1000),
    'Quantity': np.random.randint(1, 10, 1000),
    'Unit_Price': np.random.uniform(10, 1000, 1000).round(2),
    'Customer_ID': np.random.randint(1000, 2000, 1000),
    'Region': np.random.choice(['North', 'South', 'East', 'West'], 1000),
    'Sales_Person': np.random.choice(['John', 'Sarah', 'Mike', 'Emma', 'David'], 1000)
})
sales_data['Total_Amount'] = (sales_data['Quantity'] * sales_data['Unit_Price']).round(2)
sales_data = sales_data.sort_values('Date').reset_index(drop=True)
sales_data.to_csv('sample_data/sales_data.csv', index=False)
print("✓ Created sales_data.csv")

# 2. Create employees.xlsx
employees_data = pd.DataFrame({
    'Employee_ID': range(1001, 1101),
    'First_Name': np.random.choice(['John', 'Sarah', 'Mike', 'Emma', 'David', 'Lisa', 'Tom', 'Anna'], 100),
    'Last_Name': np.random.choice(['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller'], 100),
    'Department': np.random.choice(['Sales', 'IT', 'HR', 'Finance', 'Marketing'], 100),
    'Position': np.random.choice(['Manager', 'Analyst', 'Developer', 'Specialist', 'Coordinator'], 100),
    'Salary': np.random.randint(40000, 120000, 100),
    'Hire_Date': pd.date_range(start='2015-01-01', periods=100, freq='M'),
    'Email': [f'employee{i}@company.com' for i in range(1001, 1101)],
    'Active': np.random.choice([True, False], 100, p=[0.9, 0.1])
})
employees_data.to_excel('sample_data/employees.xlsx', index=False, sheet_name='Employees')
print("✓ Created employees.xlsx")

# 3. Create products.json
products = []
for i in range(50):
    products.append({
        'product_id': f'P{i+1:03d}',
        'name': np.random.choice(['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headphones', 
                                  'Webcam', 'Speaker', 'Tablet', 'Phone', 'Charger']),
        'category': np.random.choice(['Electronics', 'Accessories', 'Peripherals']),
        'price': round(np.random.uniform(10, 2000), 2),
        'stock': np.random.randint(0, 500),
        'supplier': np.random.choice(['Supplier A', 'Supplier B', 'Supplier C']),
        'rating': round(np.random.uniform(3.0, 5.0), 1),
        'specifications': {
            'weight': f'{np.random.uniform(0.1, 3.0):.2f} kg',
            'warranty': f'{np.random.choice([1, 2, 3])} years'
        }
    })

with open('sample_data/products.json', 'w') as f:
    json.dump(products, f, indent=2)
print("✓ Created products.json")

# 4. Create customers.parquet
customers_data = pd.DataFrame({
    'Customer_ID': range(1000, 1500),
    'Name': [f'Customer {i}' for i in range(1000, 1500)],
    'Email': [f'customer{i}@email.com' for i in range(1000, 1500)],
    'Age': np.random.randint(18, 80, 500),
    'Gender': np.random.choice(['Male', 'Female', 'Other'], 500),
    'City': np.random.choice(['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix'], 500),
    'State': np.random.choice(['NY', 'CA', 'IL', 'TX', 'AZ'], 500),
    'Join_Date': pd.date_range(start='2020-01-01', periods=500, freq='D'),
    'Loyalty_Points': np.random.randint(0, 10000, 500),
    'Total_Purchases': np.random.randint(1, 100, 500)
})
customers_data.to_parquet('sample_data/customers.parquet', index=False)
print("✓ Created customers.parquet")

# 5. Create SQLite database
conn = sqlite3.connect('sample_data/database.db')

# Orders table
orders = pd.DataFrame({
    'Order_ID': range(1, 201),
    'Customer_ID': np.random.randint(1000, 1500, 200),
    'Order_Date': pd.date_range(start='2023-01-01', periods=200, freq='D'),
    'Total_Amount': np.random.uniform(50, 5000, 200).round(2),
    'Status': np.random.choice(['Pending', 'Shipped', 'Delivered', 'Cancelled'], 200)
})
orders.to_sql('orders', conn, if_exists='replace', index=False)

# Products table
products_db = pd.DataFrame({
    'Product_ID': [f'P{i:03d}' for i in range(1, 51)],
    'Product_Name': np.random.choice(['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headphones'], 50),
    'Price': np.random.uniform(10, 2000, 50).round(2),
    'Stock': np.random.randint(0, 500, 50)
})
products_db.to_sql('products', conn, if_exists='replace', index=False)

# Inventory table
inventory = pd.DataFrame({
    'Product_ID': [f'P{i:03d}' for i in range(1, 51)],
    'Warehouse': np.random.choice(['Warehouse A', 'Warehouse B', 'Warehouse C'], 50),
    'Quantity': np.random.randint(0, 1000, 50),
    'Last_Updated': pd.date_range(start='2023-12-01', periods=50, freq='D')
})
inventory.to_sql('inventory', conn, if_exists='replace', index=False)

conn.close()
print("✓ Created database.db with tables: orders, products, inventory")

print("\n✅ All sample data files created successfully!")
