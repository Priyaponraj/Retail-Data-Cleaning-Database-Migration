
import pandas as pd
import numpy as np
import os

# ==========================================
# 1. CREATE CLEANED DATA FOLDER
# ==========================================

os.makedirs("data/cleaned", exist_ok=True)


# ==========================================
# 2. LOAD RAW DATASETS
# ==========================================

customers = pd.read_csv("data/raw/customers.csv")
products = pd.read_csv("data/raw/products.csv")
sales = pd.read_csv("data/raw/sales.csv")


# ==========================================
# 3. DATA CLEANING FUNCTION
# ==========================================

def clean_dataset(df, name):

    print("\n" + "=" * 50)
    print(f"CLEANING {name}")
    print("=" * 50)

    # Store original row count
    before = len(df)

    # Create independent DataFrame copy
    df = df.copy()

    # Remove duplicate records
    df = df.drop_duplicates().copy()

    # Handle missing values
    for column in df.columns:

        if df[column].isnull().any():

            if pd.api.types.is_numeric_dtype(df[column]):

                median_value = df[column].median()

                if pd.notna(median_value):
                    df[column] = df[column].fillna(
                        median_value
                    )

            else:

                df[column] = df[column].fillna(
                    "Unknown"
                )

    # Clean text columns
    text_columns = df.select_dtypes(
        include=["object"]
    ).columns

    for column in text_columns:

        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
        )

    # Cleaning statistics
    after = len(df)

    print("Records Before Cleaning :", before)
    print("Records After Cleaning  :", after)
    print("Duplicates Removed      :", before - after)
    print("Missing Values Remaining:",
          df.isnull().sum().sum())

    return df


# ==========================================
# 4. CLEAN ALL DATASETS
# ==========================================

customers = clean_dataset(
    customers, "CUSTOMERS"
)

products = clean_dataset(
    products, "PRODUCTS"
)

sales = clean_dataset(
    sales, "SALES"
)


# ==========================================
# 5. DATA TYPE CONVERSION
# ==========================================

print("\n" + "=" * 50)
print("DATA TYPE CONVERSION")
print("=" * 50)

# Customers
customers["age"] = pd.to_numeric(
    customers["age"], errors="coerce"
).astype("Int64")

# Products
products["price"] = pd.to_numeric(
    products["price"], errors="coerce"
)

# Sales
sales["quantity"] = pd.to_numeric(
    sales["quantity"], errors="coerce"
)

sales["price"] = pd.to_numeric(
    sales["price"], errors="coerce"
)

sales["sale_date"] = pd.to_datetime(
    sales["sale_date"], errors="coerce"
)

print("Data types converted successfully!")


# ==========================================
# 6. FINAL MISSING VALUE CHECK
# ==========================================

print("\nFINAL DATA QUALITY CHECK")

for name, df in [
    ("Customers", customers),
    ("Products", products),
    ("Sales", sales)
]:

    print(f"\n{name}")
    print("Missing values:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())


# ==========================================
# 7. SAVE CLEANED DATASETS
# ==========================================

customers.to_csv(
    "data/cleaned/customers_cleaned.csv",
    index=False
)

products.to_csv(
    "data/cleaned/products_cleaned.csv",
    index=False
)

sales.to_csv(
    "data/cleaned/sales_cleaned.csv",
    index=False
)


# ==========================================
# 8. FINAL MESSAGE
# ==========================================

print("\n" + "=" * 50)
print("ALL DATASETS CLEANED SUCCESSFULLY!")
print("=" * 50)

print("Saved Files:")
print("1. customers_cleaned.csv")
print("2. products_cleaned.csv")
print("3. sales_cleaned.csv")
