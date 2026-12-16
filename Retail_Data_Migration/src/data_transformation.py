# python src/data_transformation.py

import pandas as pd
import numpy as np
import os

# ==========================================
# 1. LOAD CLEANED DATASETS
# ==========================================

customers = pd.read_csv(
    "data/cleaned/customers_cleaned.csv"
)

products = pd.read_csv(
    "data/cleaned/products_cleaned.csv"
)

sales = pd.read_csv(
    "data/cleaned/sales_cleaned.csv"
)

print("All cleaned datasets loaded successfully!")

# ==========================================
# 2. MERGE SALES WITH CUSTOMERS
# ==========================================

sales_customers = pd.merge(
    sales,
    customers,
    on="customer_id",
    how="left"
)

print("\nSales and Customers merged!")
print("Rows:", len(sales_customers))

# ==========================================
# 3. MERGE WITH PRODUCTS
# ==========================================

final_df = pd.merge(
    sales_customers,
    products,
    on="product_id",
    how="left",
    suffixes=("_sale", "_product")
)

print("Products merged successfully!")

# ==========================================
# 4. CALCULATE REVENUE
# ==========================================

final_df["total_amount"] = (
    final_df["quantity"] *
    final_df["price_sale"]
)

# ==========================================
# 5. NUMPY CALCULATIONS
# ==========================================

final_df["sales_category"] = np.where(
    final_df["total_amount"] >= 10000,
    "High Value",
    "Regular Sale"
)

# ==========================================
# 6. EXTRACT MONTH
# ==========================================

final_df["sale_month"] = pd.to_datetime(
    final_df["sale_date"],
    errors="coerce"
).dt.strftime("%Y-%m")

# ==========================================
# 7. SELECT FINAL COLUMNS
# ==========================================

final_df = final_df[
    [
        "sale_id",
        "customer_id",
        "customer_name",
        "city",
        "product_id",
        "product_name",
        "category",
        "quantity",
        "price_sale",
        "total_amount",
        "sale_date",
        "sale_month",
        "sales_category"
    ]
]

# ==========================================
# 8. SAVE TRANSFORMED DATASET
# ==========================================

os.makedirs("data/processed", exist_ok=True)

final_df.to_csv(
    "data/processed/retail_transformed.csv",
    index=False
)

# ==========================================
# 9. DISPLAY RESULTS
# ==========================================

print("\n" + "=" * 50)
print("DATA TRANSFORMATION REPORT")
print("=" * 50)

print("Total Records:", len(final_df))
print("Total Columns:", len(final_df.columns))

print("\nTotal Revenue:",
      round(final_df["total_amount"].sum(), 2))

print("\nSales Category:")
print(final_df["sales_category"].value_counts())

print("\nSample Transformed Data:")
print(final_df.head())

print("\nTransformed dataset saved successfully!")
