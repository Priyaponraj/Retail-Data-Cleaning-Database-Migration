# Retail Data Cleaning & Database Migration

## Project Overview

The **Retail Data Cleaning & Database Migration** project demonstrates an end-to-end data modernization workflow using Python, Pandas, NumPy, SQL, and DuckDB.

The project works with raw retail datasets containing missing values, duplicate records, and inconsistent data formats. It profiles, cleans, and transforms the datasets before migrating them into a DuckDB analytical database for SQL-based analysis.

## Business Problem

Retail businesses often store data across multiple CSV files. These datasets may contain:

- Missing values
- Duplicate records
- Inconsistent data formats
- Incorrect data types
- Unstructured information that is difficult to analyze

This project addresses these challenges by building a structured data cleaning and migration pipeline.

## Project Objectives

- Generate sample retail datasets.
- Perform data profiling and quality checks.
- Identify and handle missing values and duplicates.
- Clean and standardize data.
- Transform and combine multiple datasets.
- Migrate cleaned data into DuckDB.
- Perform SQL queries to extract business insights.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and pipeline development |
| Pandas | Data cleaning, profiling, and transformation |
| NumPy | Numerical operations and conditional logic |
| SQL | Data querying and analysis |
| DuckDB | Analytical database and data migration |
| CSV | Raw and cleaned data storage |

## Project Structure

```text
Retail_Data_Migration/
│
├── data/
│   ├── raw/
│   │   ├── customers.csv
│   │   ├── products.csv
│   │   └── sales.csv
│   │
│   ├── cleaned/
│   │   ├── customers_cleaned.csv
│   │   ├── products_cleaned.csv
│   │   └── sales_cleaned.csv
│   │
│   └── processed/
│       └── retail_transformed.csv
│
├── database/
│   └── retail.duckdb
│
├── src/
│   ├── generate_data.py
│   ├── data_profiling.py
│   ├── data_cleaning.py
│   ├── data_transformation.py
│   ├── database_migration.py
│   └── sql_analysis.py
│
├── main.py
├── requirements.txt
└── README.md
```

## Dataset Description

The project uses three sample retail datasets generated using Python.

| Dataset | Original Records | Columns |
|---|---:|---:|
| Customers | 102 | 5 |
| Products | 31 | 4 |
| Sales | 503 | 6 |
| **Total** | **636** | **15** |

### 1. Customers
Contains customer information such as customer ID, name, city, age, and email.

### 2. Products
Contains product details such as product ID, product name, category, and price.

### 3. Sales
Contains transaction information such as sale ID, customer ID, product ID, quantity, sale date, and price.

## Project Workflow

### Step 1: Data Generation
Generated sample retail datasets using Pandas and NumPy and saved them as CSV files.

### Step 2: Data Profiling
Analyzed datasets to identify:
- Dataset dimensions
- Column names and data types
- Missing values
- Duplicate records
- Statistical summaries

### Step 3: Data Cleaning
Applied the following cleaning operations:
- Removed duplicate records.
- Handled missing numerical values using median imputation.
- Replaced missing text values with `Unknown`.
- Removed unnecessary whitespace.
- Converted columns into appropriate data types.

### Step 4: Data Transformation
- Combined customers, products, and sales datasets using joins.
- Calculated total sales amount.
- Categorized transactions into High Value and Regular Sale.
- Extracted monthly sales information.
- Exported the transformed dataset.

### Step 5: Database Migration
Migrated the cleaned datasets into DuckDB.

Created three database tables:
- `customers`
- `products`
- `sales`

Verified the migration by checking the record counts.

### Step 6: SQL Analysis
Performed SQL queries to analyze:
- Total retail revenue
- Top 5 products by quantity sold
- Monthly revenue trends
- Top 10 customers by spending
- Sales performance by product category

## Data Cleaning Results

| Dataset | Before Cleaning | After Cleaning | Duplicates Removed |
|---|---:|---:|---:|
| Customers | 102 | 100 | 2 |
| Products | 31 | 30 | 1 |
| Sales | 503 | 500 | 3 |
| **Total** | **636** | **630** | **6** |

The cleaning process removed six duplicate records and handled the intentionally introduced missing values.

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/Priyaponraj/Retail-Data-Cleaning-and-Database-Migration.git
```

### 2. Navigate to the Project Folder

```bash
cd Retail-Data-Cleaning-and-Database-Migration
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Project Steps

Execute these commands in order:

```bash
python src/generate_data.py
python src/data_profiling.py
python src/data_cleaning.py
python src/data_transformation.py
python src/database_migration.py
python src/sql_analysis.py
```

**Note:** Run each step in order because later scripts depend on files generated by earlier steps.

## Key Outcomes

- Built an end-to-end retail data cleaning and migration pipeline.
- Processed three related datasets containing 636 original records.
- Removed six duplicate records.
- Handled missing values and standardized data types.
- Combined multiple datasets for analytical processing.
- Migrated 630 cleaned records into three DuckDB tables.
- Performed SQL-based retail sales analysis.

## Future Enhancements

- Integrate real-world retail datasets.
- Automate the data migration pipeline.
- Add advanced data validation and logging.
- Build interactive dashboards using Power BI.
- Implement scheduled data processing.

## Author

**Priya Darshini P.**

B.E. Computer Science and Engineering | Aspiring Data Analyst

- GitHub: [Priyaponraj](https://github.com/Priyaponraj)
- LinkedIn: [Priya Darshini](https://www.linkedin.com/in/priyadarshiniponraj15/)

---

⭐ If you find this project useful, consider giving it a star!
