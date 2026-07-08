from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col,
    round,
    when,
    rand
)

spark = (
    SparkSession.builder
    .appName("Agentic AdTech Silver Layer")
    .getOrCreate()
)

print("Silver Transformation Started")

# Read Bronze Tables

ad_df = spark.read.parquet(
    "data/bronze/ad_table"
)

user_df = spark.read.parquet(
    "data/bronze/user_table"
)

# Rename duplicate columns

user_df = user_df.withColumnRenamed(
    "platform_source",
    "user_platform_source"
)

ad_df = ad_df.withColumnRenamed(
    "platform_source",
    "ad_platform_source"
)

print("Ad Records:", ad_df.count())
print("User Records:", user_df.count())

silver_df = user_df.join(
    ad_df,
    on="ad_reference_id",
    how="inner"
)
silver_df = silver_df.withColumn(
    "roas",
    round(
        col("revenue_generated") /
        col("ad_cost"),
        2
    )
)

silver_df = silver_df.withColumn(
    "ctr",
    round(
        (col("clicks") / col("impressions")) * 100,
        2
    )
)

silver_df = silver_df.withColumn(
    "conversion_rate",
    round(
        (col("approved_conversions") / col("clicks")) * 100,
        2
    )
)

silver_df = silver_df.withColumn(
    "watch_ratio",
    when(
        col("ad_video_length").isNotNull(),
        round(
            col("watch_duration") /
            col("ad_video_length"),
            2
        )
    ).otherwise(0)
)

silver_df = silver_df.withColumn(
    "is_converted",
    when(
        (col("user_clicked") == 1)
        & (col("watch_ratio") >= 0.50)
        & (col("ctr") >= 5)
        & (col("conversion_rate") >= 5),
        1
    ).otherwise(0)
)

print("\nJoined Records:", silver_df.count())

#print("\nSilver Schema:")
#silver_df.printSchema()

#silver_df.select(
 #   "ad_reference_id",
  #  "ctr",
   # "conversion_rate",
    #"roas",
    #"watch_ratio"
#).show(10, truncate=False)

print("\nConversion Summary")

silver_df.groupBy(
    "is_converted"
).count().show()

silver_df.write \
    .mode("overwrite") \
    .parquet("data/silver/silver_campaign_user")

print(
    "\nSilver Dataset Saved Successfully"
)
spark.stop()
