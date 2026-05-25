from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col, sum, count, round, month, year,
    desc, concat_ws
)

HDFS = "hdfs://namenode:9000"
PROC = f"{HDFS}/data/processed"
DW   = f"{HDFS}/data/warehouse"

def create_spark():
    return SparkSession.builder \
        .appName("EcommerceTransform") \
        .config("spark.hadoop.fs.defaultFS", "hdfs://namenode:9000") \
        .master("local[*]") \
        .getOrCreate()

def revenue_by_category(spark, orders, products):
    print("Building revenue_by_category...")
    df = orders.join(products, "product_id") \
               .groupBy("category") \
               .agg(
                   round(sum("total_amount"), 2).alias("total_revenue"),
                   count("order_id").alias("total_orders"),
                   round(sum("total_amount") / count("order_id"), 2).alias("avg_order_value")
               ) \
               .orderBy(desc("total_revenue"))

    df.write.mode("overwrite").parquet(f"{DW}/revenue_by_category")
    df.show()
    print(f"  Done: {df.count()} categories")
    return df

def customer_ltv(spark, orders, customers):
    print("Building customer_ltv...")
    df = orders.join(customers, "customer_id") \
               .groupBy("customer_id", "name", "city", "is_premium") \
               .agg(
                   round(sum("total_amount"), 2).alias("lifetime_value"),
                   count("order_id").alias("total_orders"),
                   round(sum("total_amount") / count("order_id"), 2).alias("avg_order_value")
               ) \
               .orderBy(desc("lifetime_value"))

    df.write.mode("overwrite").parquet(f"{DW}/customer_ltv")
    df.show(10)
    print(f"  Done: {df.count()} customers")
    return df

def monthly_order_trends(spark, orders):
    print("Building monthly_order_trends...")
    df = orders.withColumn("year",  year(col("order_date"))) \
               .withColumn("month", month(col("order_date"))) \
               .groupBy("year", "month") \
               .agg(
                   count("order_id").alias("total_orders"),
                   round(sum("total_amount"), 2).alias("total_revenue")
               ) \
               .withColumn("year_month", concat_ws("-", col("year"), col("month"))) \
               .orderBy("year", "month")

    df.write.mode("overwrite").parquet(f"{DW}/monthly_order_trends")
    df.show()
    print(f"  Done: {df.count()} months")
    return df

def order_status_breakdown(spark, orders):
    print("Building order_status_breakdown...")
    df = orders.groupBy("status") \
               .agg(
                   count("order_id").alias("total_orders"),
                   round(sum("total_amount"), 2).alias("total_revenue")
               ) \
               .orderBy(desc("total_orders"))

    df.write.mode("overwrite").parquet(f"{DW}/order_status_breakdown")
    df.show()
    print(f"  Done: {df.count()} statuses")
    return df

if __name__ == "__main__":
    spark = create_spark()
    spark.sparkContext.setLogLevel("ERROR")

    print("Loading processed datasets...")
    orders   = spark.read.parquet(f"{PROC}/orders")
    products = spark.read.parquet(f"{PROC}/products")
    customers = spark.read.parquet(f"{PROC}/customers")

    revenue_by_category(spark, orders, products)
    customer_ltv(spark, orders, customers)
    monthly_order_trends(spark, orders)
    order_status_breakdown(spark, orders)

    spark.stop()
    print("\nAll transformations complete!")