from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    avg,
    sum,
    round,
    count
)

spark = (
    SparkSession.builder
    .appName("Agentic AdTech Gold Layer")
    .getOrCreate()
)

print("Gold Aggregation Started")

silver_df = spark.read.parquet(
    "data/silver/silver_campaign_user"
)

print(
    "Silver Records:",
    silver_df.count()
)
gold_platform_df = (
    silver_df
    .groupBy("ad_platform_source")
    .agg(
        round(avg("roas"), 2).alias("avg_roas"),
        round(avg("ctr"), 2).alias("avg_ctr"),
        round(avg("conversion_rate"), 2).alias(
            "avg_conversion_rate"
        ),
        round(
            sum("revenue_generated"),
            2
        ).alias("total_revenue"),
        round(
            sum("ad_cost"),
            2
        ).alias("total_ad_cost"),
        count("*").alias("total_records")
    )
)

print("\nPlatform Performance")

gold_platform_df.show(
    truncate=False
)

gold_demographic_df = (
    silver_df
    .groupBy(
        "user_age",
        "user_gender",
        "device_type"
    )
    .agg(
        round(avg("roas"), 2).alias("avg_roas"),
        round(avg("ctr"), 2).alias("avg_ctr"),
        round(
            avg("conversion_rate"),
            2
        ).alias("avg_conversion_rate"),
        count("*").alias("total_users")
    )
)

print("\nDemographic Performance")

gold_demographic_df.show(
    10,
    truncate=False
)

gold_platform_df.write \
    .mode("overwrite") \
    .parquet(
        "data/gold/gold_platform_performance"
    )

print(
    "\nGold Platform Dataset Saved Successfully"
)

gold_demographic_df.write \
    .mode("overwrite") \
    .parquet(
        "data/gold/gold_demographic_performance"
    )

print(
    "\nGold Demographic Dataset Saved Successfully"
)

spark.stop()
