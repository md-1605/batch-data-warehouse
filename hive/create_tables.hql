CREATE DATABASE IF NOT EXISTS ecommerce;

USE ecommerce;

-- Revenue by category
CREATE EXTERNAL TABLE IF NOT EXISTS revenue_by_category (
    category        STRING,
    total_revenue   DOUBLE,
    total_orders    BIGINT,
    avg_order_value DOUBLE
)
STORED AS PARQUET
LOCATION 'hdfs://namenode:9000/data/warehouse/revenue_by_category';

-- Customer LTV
CREATE EXTERNAL TABLE IF NOT EXISTS customer_ltv (
    customer_id     STRING,
    name            STRING,
    city            STRING,
    is_premium      BOOLEAN,
    lifetime_value  DOUBLE,
    total_orders    BIGINT,
    avg_order_value DOUBLE
)
STORED AS PARQUET
LOCATION 'hdfs://namenode:9000/data/warehouse/customer_ltv';

-- Monthly order trends
CREATE EXTERNAL TABLE IF NOT EXISTS monthly_order_trends (
    year          INT,
    month         INT,
    total_orders  BIGINT,
    total_revenue DOUBLE,
    year_month    STRING
)
STORED AS PARQUET
LOCATION 'hdfs://namenode:9000/data/warehouse/monthly_order_trends';

-- Order status breakdown
CREATE EXTERNAL TABLE IF NOT EXISTS order_status_breakdown (
    status        STRING,
    total_orders  BIGINT,
    total_revenue DOUBLE
)
STORED AS PARQUET
LOCATION 'hdfs://namenode:9000/data/warehouse/order_status_breakdown';

-- Raw tables
CREATE EXTERNAL TABLE IF NOT EXISTS customers (
    customer_id STRING,
    name        STRING,
    email       STRING,
    city        STRING,
    signup_date STRING,
    is_premium  BOOLEAN
)
STORED AS PARQUET
LOCATION 'hdfs://namenode:9000/data/processed/customers';

CREATE EXTERNAL TABLE IF NOT EXISTS products (
    product_id STRING,
    name       STRING,
    category   STRING,
    price      DOUBLE,
    stock      INT
)
STORED AS PARQUET
LOCATION 'hdfs://namenode:9000/data/processed/products';

CREATE EXTERNAL TABLE IF NOT EXISTS orders (
    order_id     STRING,
    customer_id  STRING,
    product_id   STRING,
    quantity     INT,
    total_amount DOUBLE,
    order_date   STRING,
    status       STRING
)
STORED AS PARQUET
LOCATION 'hdfs://namenode:9000/data/processed/orders';

SHOW TABLES;