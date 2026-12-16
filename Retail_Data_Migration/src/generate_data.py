# python src/generate_data.py

import pandas as pd
import numpy as np
import os

# Create raw data folder
os.makedirs("data/raw", exist_ok=True)

np.random.seed(42)

# 1. Customers dataset
customers = pd.DataFrame({
    "customer_id": range(1, 101),
    "customer_name": [
        f"Customer_{i}" for i in range(1, 101)
    ],
    "city": np.random.choice(
        ["Chennai", "Mumbai", "Delhi", "Bangalore", None],
        100
    ),
    "age": np.random.randint(18, 65, 100),
    "email": [
        f"customer{i}@gmail.com" for i in range(1, 101)
    ]
})

# Add missing values and duplicates
customers.loc[5, "city"] = None
customers.loc[10, "age"] = np.nan
customers = pd.concat(
    [customers, customers.iloc[[0, 1]]],
    ignore_index=True
)

customers.to_csv(
    "data/raw/customers.csv", index=False
)


# 2. Products dataset
products = pd.DataFrame({
    "product_id": range(1, 31),
    "product_name": [
        f"Product_{i}" for i in range(1, 31)
    ],
    "category": np.random.choice(
        ["Electronics", "Clothing", "Furniture"],
        30
    ),
    "price": np.random.randint(100, 5000, 30)
})

products.loc[3, "price"] = np.nan

products = pd.concat(
    [products, products.iloc[[0]]],
    ignore_index=True
)

products.to_csv(
    "data/raw/products.csv", index=False
)


# 3. Sales dataset
sales = pd.DataFrame({
    "sale_id": range(1, 501),
    "customer_id": np.random.randint(1, 101, 500),
    "product_id": np.random.randint(1, 31, 500),
    "quantity": np.random.randint(1, 10, 500),
    "sale_date": pd.date_range(
        start="2026-01-01",
        periods=500,
        freq="D"
    ),
    "price": np.random.randint(100, 5000, 500)
})

sales.loc[10, "quantity"] = np.nan

sales = pd.concat(
    [sales, sales.iloc[[0, 1, 2]]],
    ignore_index=True
)

sales.to_csv(
    "data/raw/sales.csv", index=False
)

print("================================")
print("SAMPLE DATASETS CREATED")
print("================================")

print("Customers:", len(customers))
print("Products :", len(products))
print("Sales    :", len(sales))

print("\nCSV files saved successfully!")
