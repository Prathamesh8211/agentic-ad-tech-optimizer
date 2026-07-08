from pyspark.sql import SparkSession


def get_budget_recommendation(spark):

    gold_df = spark.read.parquet(
        "data/gold/gold_platform_performance"
    )

    rows = (
        gold_df
        .orderBy(
            gold_df.avg_roas.desc()
        )
        .collect()
    )

    best_platform = rows[0]
    worst_platform = rows[-1]

    roas_gain_pct = round(
        (
            best_platform["avg_roas"]
            -
            worst_platform["avg_roas"]
        )
        /
        worst_platform["avg_roas"]
        * 100,
        2
    )

    result = {
        "best_platform": best_platform["ad_platform_source"],
        "best_roas": best_platform["avg_roas"],
        "worst_platform": worst_platform["ad_platform_source"],
        "worst_roas": worst_platform["avg_roas"],
        "improvement_pct": roas_gain_pct
    }

    return result


if __name__ == "__main__":

    spark = (
        SparkSession.builder
        .appName("Budget Optimization Agent")
        .getOrCreate()
    )

    result = get_budget_recommendation(
        spark
    )

    print("\n=== Optimization Summary ===\n")

    print(
        f"Best Platform: "
        f"{result['best_platform']}"
    )

    print(
        f"Best ROAS: "
        f"{result['best_roas']}"
    )

    print()

    print(
        f"Worst Platform: "
        f"{result['worst_platform']}"
    )

    print(
        f"Worst ROAS: "
        f"{result['worst_roas']}"
    )

    print()

    print(
        f"Potential ROAS Improvement: "
        f"{result['improvement_pct']}%"
    )

    spark.stop()
