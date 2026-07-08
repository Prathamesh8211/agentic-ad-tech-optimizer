from pyspark.sql import SparkSession

from budget_optimization import (
    get_budget_recommendation
)

from audience_targeting_agent import (
    get_audience_recommendation
)

from purchase_prediction_agent import (
    get_conversion_prediction
)


spark = (
    SparkSession.builder
    .appName("Agentic Ad Tech Optimizer")
    .getOrCreate()
)


budget = get_budget_recommendation(
    spark
)

audience = get_audience_recommendation(
    spark
)

prediction = get_conversion_prediction(
    spark
)

print("\n=================================")
print("AGENTIC AD TECH OPTIMIZER")
print("=================================\n")


print("=== Budget Agent ===\n")

print(
    f"Best Platform: "
    f"{budget['best_platform']}"
)

print(
    f"Best ROAS: "
    f"{budget['best_roas']}"
)


print("\n=== Audience Agent ===\n")

print(
    f"Age: "
    f"{audience['age']}"
)

print(
    f"Gender: "
    f"{audience['gender']}"
)

print(
    f"Device: "
    f"{audience['device']}"
)

print(
    f"Expected ROAS: "
    f"{audience['expected_roas']}"
)

print("\n=== Prediction Agent ===\n")

if prediction["prediction"] == 1:
    print(
        "Likely To Convert: YES"
    )
else:
    print(
        "Likely To Convert: NO"
    )

print(
    f"Confidence: "
    f"{prediction['confidence']}%"
)

print("\n=== Final Recommendation ===\n")

print(
    f"Increase budget on "
    f"{budget['best_platform']}."
)

print(
    f"Target "
    f"{audience['gender']} "
    
    f"{audience['device']} devices."
)

if prediction["prediction"] == 1:

    print(
        "High conversion potential detected."
    )

else:

    print(
        "Low conversion potential detected."
    )

print(
    f"Expected ROAS uplift: "
    f"{budget['improvement_pct']}%"
)


spark.stop()
