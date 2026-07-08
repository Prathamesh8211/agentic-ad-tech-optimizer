from pyspark.sql import SparkSession
import sqlite3

spark = (
    SparkSession.builder
    .appName("Gold Export")
    .getOrCreate()
)

print("Export Started")

# Read Gold Tables

platform_df = spark.read.parquet(
    "data/gold/gold_platform_performance"
)

demographic_df = spark.read.parquet(
    "data/gold/gold_demographic_performance"
)

# Convert To Pandas

platform_pdf = platform_df.toPandas()
demographic_pdf = demographic_df.toPandas()

# SQLite Connection

conn = sqlite3.connect(
    "dashboard.db"
)

# Export Tables

platform_pdf.to_sql(
    "platform_performance",
    conn,
    if_exists="replace",
    index=False
)

demographic_pdf.to_sql(
    "demographic_performance",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Dashboard Database Created")

spark.stop()
