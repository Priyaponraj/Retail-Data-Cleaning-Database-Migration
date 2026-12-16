# python src/database_migration.py


import duckdb
import pandas as pd
import os

# ==========================================
# 1. CREATE DATABASE FOLDER
# ==========================================

os.makedirs("database", exist_ok=True)

# ==========================================
# 2. CONNECT TO DUCKDB
# ==========================================

connection = duckdb.connect(
    "database/retail.duckdb"
)

print("DuckDB connected successfully!")

try:

    # ======================================
    # 3. LOAD CLEANED CSV DATASETS
    # ======================================

    customers = pd.read_csv(
        "data/cleaned/customers_cleaned.csv"
    )

    products = pd.read_csv(
        "data/cleaned/products_cleaned.csv"
    )

    sales = pd.read_csv(
        "data/cleaned/sales_cleaned.csv"
    )

    print("\nCSV datasets loaded successfully!")

    # ======================================
    # 4. REGISTER DATAFRAMES
    # ======================================

    connection.register("customers_df", customers)
    connection.register("products_df", products)
    connection.register("sales_df", sales)

    # ======================================
    # 5. CREATE DATABASE TABLES
    # ======================================

    connection.execute("""
        CREATE OR REPLACE TABLE customers AS
        SELECT * FROM customers_df
    """)

    connection.execute("""
        CREATE OR REPLACE TABLE products AS
        SELECT * FROM products_df
    """)

    connection.execute("""
        CREATE OR REPLACE TABLE sales AS
        SELECT * FROM sales_df
    """)

    print("\nDatabase tables created successfully!")

    # ======================================
    # 6. VERIFY MIGRATED RECORDS
    # ======================================

    tables = ["customers", "products", "sales"]

    print("\n========== MIGRATION REPORT ==========")

    for table in tables:

        result = connection.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()

        print(f"{table}: {result[0]} records migrated")

    # ======================================
    # 7. DISPLAY TABLE NAMES
    # ======================================

    print("\nAvailable Database Tables:")

    result = connection.execute("""
        SHOW TABLES
    """).fetchdf()

    print(result)

    print("\nDATABASE MIGRATION COMPLETED!")

finally:

    connection.close()
    print("\nDatabase connection closed.")
