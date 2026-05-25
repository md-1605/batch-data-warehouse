from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim, lower, when, to_date

HDFS = "hdfs://namenode:9000"
RAW  = f"{HDFS}/data/raw"
PROC = f"{HDFS}/data/processed"

def create_spark():
    return SparkSession.builder \
        .appName("EcommerceClean") \
        .config("spark.hadoop.fs.defaultFS", "hdfs://localhost:9000") \
        .master("local[*]") \
        .getOrCreate()

def clean_customers(spark):
    print("Cleaning customers...")
    df = spark.read.csv(f"{RAW}/customers/customers.csv", header=True, inferSchema=True)

    df = df.dropDuplicates(["customer_id"]) \
           .filter(col("customer_id").isNotNull()) \
           .filter(col("email").isNotNull()) \
           .withColumn("name",  trim(col("name"))) \
           .withColumn("email", lower(trim(col("email")))) \
           .withColumn("city",  trim(col("city"))) \
           .withColumn("signup_date", to_date(col("signup_date"), "yyyy-MM-dd")) \
           .withColumn("is_premium", col("is_premium").cast("boolean"))

    df.write.mode("overwrite").parquet(f"{PROC}/customers")
    print(f"  Customers cleaned: {df.count()} rows written to {PROC}/customers")
    return df

def clean_products(spark):
    print("Cleaning products...")
    df = spark.read.csv(f"{RAW}/products/products.csv", header=True, inferSchema=True)

    df = df.dropDuplicates(["product_id"]) \
           .filter(col("product_id").isNotNull()) \
           .filter(col("price") > 0) \
           .withColumn("name",     trim(col("name"))) \
           .withColumn("category", trim(col("category"))) \
           .withColumn("price",    col("price").cast("double")) \
           .withColumn("stock",    col("stock").cast("integer")) \
           .withColumn("stock",    when(col("stock") < 0, 0).otherwise(col("stock")))

    df.write.mode("overwrite").parquet(f"{PROC}/products")
    print(f"  Products cleaned: {df.count()} rows written to {PROC}/products")
    return df

def clean_orders(spark):
    print("Cleaning orders...")
    df = spark.read.csv(f"{RAW}/orders/orders.csv", header=True, inferSchema=True)

    df = df.dropDuplicates(["order_id"]) \
           .filter(col("order_id").isNotNull()) \
           .filter(col("customer_id").isNotNull()) \
           .filter(col("product_id").isNotNull()) \
           .filter(col("total_amount") > 0) \
           .withColumn("order_date",    to_date(col("order_date"), "yyyy-MM-dd")) \
           .withColumn("quantity",      col("quantity").cast("integer")) \
           .withColumn("total_amount",  col("total_amount").cast("double")) \
           .withColumn("status",        lower(trim(col("status"))))

    df.write.mode("overwrite").parquet(f"{PROC}/orders")
    print(f"  Orders cleaned: {df.count()} rows written to {PROC}/orders")
    return df

if __name__ == "__main__":
    spark = create_spark()
    spark.sparkContext.setLogLevel("ERROR")

    clean_customers(spark)
    clean_products(spark)
    clean_orders(spark)

    spark.stop()
    print("\nAll datasets cleaned and written to HDFS processed zone!")