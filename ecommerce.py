# =============================================
# E-Commerce ETL Pipeline
# Script: etl_pipeline.py
# Author: Chandra Kumar
# Date: 02-03-2026
# =============================================

import psycopg2
from config import SOURCE_DB

source_conn = psycopg2.connect(**SOURCE_DB)
source_cursor = source_conn.cursor()

print("Connected to both databases!")

# TEMP TABLE 1 - CUSTOMERS
sql_create_temp_customers = '''
    CREATE TEMP TABLE temp_customers AS
    SELECT
        customer_id,
        customer_name,
        city,
        gender,
        age,
        CASE
            WHEN age BETWEEN 18 AND 25 THEN 'Young'
            WHEN age BETWEEN 26 AND 35 THEN 'Mid'
            ELSE 'Senior'
        END AS age_group
    FROM customers
'''
source_cursor.execute(sql_create_temp_customers)
print("temp_customers created!")

# TEMP TABLE 2 - PRODUCTS
sql_create_temp_products = '''
    CREATE TEMP TABLE temp_products AS
    SELECT
        product_id,
        product_name,
        category,
        brand,
        price,
        CASE
            WHEN price < 2000 THEN 'Budget'
            WHEN price BETWEEN 2000 AND 20000 THEN 'Mid-Range'
            ELSE 'Premium'
        END AS price_category
    FROM products
'''
source_cursor.execute(sql_create_temp_products)
print("temp_products created!")

# TEMP TABLE 3 - ORDERS
sql_create_temp_orders = '''
    CREATE TEMP TABLE temp_orders AS
    SELECT
        order_id,
        customer_id,
        product_id,
        order_date,
        quantity,
        discount_percent,
        payment_method,
        order_status,
        CASE
            WHEN order_status = 'Delivered' THEN 'Completed'
            WHEN order_status IN ('Shipped', 'Processing') THEN 'In-Progress'
            ELSE 'Pending'
        END AS order_flag
    FROM orders
'''
source_cursor.execute(sql_create_temp_orders)
print("temp_orders created!")

# FINAL TEMP TABLE - JOIN ALL
sql_create_temp_final = '''
    CREATE TEMP TABLE temp_final AS
    SELECT
        o.order_id,
        c.customer_name,
        c.city,
        c.gender,
        c.age_group,
        p.product_name,
        p.category,
        p.brand,
        p.price_category,
        o.order_date,
        o.quantity,
        p.price,
        o.discount_percent,
        ROUND((p.price * o.quantity) * (1 - o.discount_percent / 100), 2) AS final_amount,
        o.payment_method,
        o.order_status,
        o.order_flag
    FROM temp_orders o
    JOIN temp_customers c ON o.customer_id = c.customer_id
    JOIN temp_products p ON o.product_id = p.product_id
    ORDER BY o.order_date
'''
source_cursor.execute(sql_create_temp_final)
print("temp_final created!")

# FETCH FROM SOURCE AND INSERT INTO DESTINATION
sql_insert_destination = '''
    INSERT INTO final_order_report (
        order_id,
        customer_name,
        city,
        gender,
        age_group,
        product_name,
        category,
        brand,
        price_category,
        order_date,
        quantity,
        price,
        discount_percent,
        final_amount,
        payment_method,
        order_status,
        order_flag,
        loaded_at
    )
    SELECT
        order_id,
        customer_name,
        city,
        gender,
        age_group,
        product_name,
        category,
        brand,
        price_category,
        order_date,
        quantity,
        price,
        discount_percent,
        final_amount,
        payment_method,
        order_status,
        order_flag,
        NOW() AS loaded_at
    FROM temp_final
'''
source_cursor.execute(sql_insert_destination)
source_conn.commit()
print("Data loaded into final_order_report!")

source_conn.close()
print("ETL Pipeline Completed!")
