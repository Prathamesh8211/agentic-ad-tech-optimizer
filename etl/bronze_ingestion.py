from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("Agentic AdTech Bronze Layer")
    .getOrCreate()
)

print("\n=== Spark Session Started ===")

# Load Ad Table
ad_df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv("data/raw/ad_table.csv")
)

# Load User Table
user_df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv("data/raw/user_table.csv")
)

print("\n=== AD TABLE COUNT ===")
print(ad_df.count())

print("\n=== USER TABLE COUNT ===")
print(user_df.count())

print("\n=== AD TABLE SCHEMA ===")
ad_df.printSchema()

print("\n=== USER TABLE SCHEMA ===")
user_df.printSchema()

ad_df.write \
    .mode("overwrite") \
    .parquet("data/bronze/ad_table")
user_df.write \
    .mode("overwrite") \
    .parquet("data/bronze/user_table")
print("\n=== Bronze Layer Created Successfully ===")

spark.stop()
