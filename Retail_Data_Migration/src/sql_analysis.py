#python src/sql_analysis.py

import duckdb

# ==========================================
# 1. CONNECT TO DATABASE
# ==========================================

con = duckdb.connect("database/retail.duckdb")

print("Connected to Retail Database!")

# ==========================================
# QUERY 1: TOTAL REVENUE
# ==========================================

print("\n========== TOTAL REVENUE ==========")

query1 = """
SELECT
    SUM(s.quantity * s.price) AS total_revenue
FROM sales s
"""

result = con.execute(query1).fetchdf()
print(result)


# ==========================================
# QUERY 2: TOP 5 SELLING PRODUCTS
# ==========================================

print("\n========== TOP 5 PRODUCTS ==========")

query2 = """
SELECT
    p.product_name,
    SUM(s.quantity) AS total_quantity
FROM sales s
JOIN products p
    ON s.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_quantity DESC
LIMIT 5
"""

result = con.execute(query2).fetchdf()
print(result)


# ==========================================
# QUERY 3: MONTHLY REVENUE
# ==========================================

print("\n========== MONTHLY REVENUE ==========")

query3 = """
SELECT
    STRFTIME(
        CAST(sale_date AS DATE), '%Y-%m'
    ) AS month,
    ROUND(SUM(quantity * price), 2) AS revenue
FROM sales
GROUP BY month
ORDER BY month
"""

result = con.execute(query3).fetchdf()
print(result)


# ==========================================
# QUERY 4: CUSTOMER PURCHASE ANALYSIS
# ==========================================

print("\n========== CUSTOMER ANALYSIS ==========")

query4 = """
SELECT
    c.customer_name,
    COUNT(s.sale_id) AS total_orders,
    ROUND(
        SUM(s.quantity * s.price), 2
    ) AS total_spending
FROM sales s
JOIN customers c
    ON s.customer_id = c.customer_id
GROUP BY c.customer_id, c.customer_name
ORDER BY total_spending DESC
LIMIT 10
"""

result = con.execute(query4).fetchdf()
print(result)


# ==========================================
# QUERY 5: CATEGORY PERFORMANCE
# ==========================================

print("\n========== CATEGORY PERFORMANCE ==========")

query5 = """
SELECT
    p.category,
    SUM(s.quantity) AS total_quantity,
    ROUND(
        SUM(s.quantity * s.price), 2
    ) AS total_revenue
FROM sales s
JOIN products p
    ON s.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC
"""

result = con.execute(query5).fetchdf()
print(result)


# ==========================================
# CLOSE DATABASE
# ==========================================

con.close()

print("\nSQL ANALYSIS COMPLETED SUCCESSFULLY!")
