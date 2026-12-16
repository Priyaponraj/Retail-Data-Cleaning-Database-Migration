Retail_Data_Migration/
│
├── data/
│   ├── raw/
│   │   ├── customers.csv
│   │   ├── products.csv
│   │   └── sales.csv
│   │
│   └── cleaned/
│
├── database/
│   └── retail.duckdb
│
├── src/
│   ├── data_profiling.py
│   ├── data_cleaning.py
│   ├── data_transformation.py
│   ├── database_migration.py
│   └── sql_analysis.py
│
├── main.py
└── requirements.txt


5. Interview questions
Q1. What is DuckDB?

DuckDB is an analytical database designed for fast SQL queries and analytical workloads.

Q2. Why use DuckDB with Pandas?

DuckDB allows us to execute SQL queries directly on Pandas DataFrames and structured datasets.

Q3. What is data migration?

Data migration is the process of moving data from one storage system or format to another while maintaining data quality and consistency.