# python src/data_profiling.py


import pandas as pd
import numpy as np

# Load datasets
customers = pd.read_csv("data/raw/customers.csv")
products = pd.read_csv("data/raw/products.csv")
sales = pd.read_csv("data/raw/sales.csv")


def profile_dataset(df, dataset_name):

    print("\n" + "=" * 50)
    print(f"DATA PROFILING: {dataset_name}")
    print("=" * 50)

    # Basic information
    print("\nTotal Rows:", df.shape[0])
    print("Total Columns:", df.shape[1])

    # Column names
    print("\nColumn Names:")
    print(df.columns.tolist())

    # Data types
    print("\nData Types:")
    print(df.dtypes)

    # Missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Duplicate records
    print("\nDuplicate Records:")
    print(df.duplicated().sum())

    # Numerical summary
    print("\nNumerical Summary:")
    print(df.describe())

    # Missing percentage
    missing_percentage = (
        df.isnull().sum() / len(df) * 100
    )

    print("\nMissing Value Percentage:")
    print(missing_percentage.round(2))


# Profile all datasets
profile_dataset(customers, "CUSTOMERS")
profile_dataset(products, "PRODUCTS")
profile_dataset(sales, "SALES")

print("\nDATA PROFILING COMPLETED!")
