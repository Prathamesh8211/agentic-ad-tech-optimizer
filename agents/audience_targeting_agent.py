from pyspark.sql import SparkSession


def get_audience_recommendation(spark):

    gold_df = spark.read.parquet(
        "data/gold/gold_demographic_performance"
    )

    best_segment = (
        gold_df
        .orderBy(
            gold_df.avg_roas.desc()
        )
        .first()
    )

    result = {
        "age": best_segment["user_age"],
        "gender": best_segment["user_gender"],
        "device": best_segment["device_type"],
        "expected_roas": best_segment["avg_roas"],
        "expected_ctr": best_segment["avg_ctr"]
    }

    return result


if __name__ == "__main__":

    spark = (
        SparkSession.builder
        .appName("Audience Targeting Agent")
        .getOrCreate()
    )

    result = get_audience_recommendation(
        spark
    )

    print(
        "\n=== Audience Targeting Recommendation ===\n"
    )

    print(
        f"Age: {result['age']}"
    )

    print(
        f"Gender: {result['gender']}"
    )

    print(
        f"Device: {result['device']}"
    )

    print(
        f"Expected ROAS: "
        f"{result['expected_roas']}"
    )

    print(
        f"Expected CTR: "
        f"{result['expected_ctr']}"
    )

    print(
        "\nRecommendation:"
    )

    print(
        "Increase campaign exposure "
        "to this demographic segment."
    )

    spark.stop()
