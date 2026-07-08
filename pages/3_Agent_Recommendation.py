import streamlit as st
from pyspark.sql import SparkSession

from agents.budget_optimization import (
    get_budget_recommendation
)

from agents.audience_targeting_agent import (
    get_audience_recommendation
)

from agents.purchase_prediction_agent import (
    get_conversion_prediction
)


@st.cache_resource
def get_spark():

    return (
        SparkSession.builder
        .appName("Agent Recommendation")
        .getOrCreate()
    )


st.title("🤖 Agent Recommendations")

if st.button(
    "Run Agent Workflow"
):

    spark = get_spark()

    budget = get_budget_recommendation(
        spark
    )

    audience = get_audience_recommendation(
        spark
    )

    prediction = get_conversion_prediction(
        spark
    )

    st.subheader(
        "Budget Agent"
    )

    st.success(
        f"""
Best Platform: {budget['best_platform']}

Best ROAS: {budget['best_roas']}
"""
    )

    st.subheader(
        "Audience Agent"
    )

    st.success(
        f"""
Age: {audience['age']}

Gender: {audience['gender']}

Device: {audience['device']}

Expected ROAS: {audience['expected_roas']}
"""
    )

    st.subheader(
        "Prediction Agent"
    )

    st.success(
        f"""
Likely To Convert:
{'YES' if prediction['prediction'] == 1 else 'NO'}

Confidence:
{prediction['confidence']}%
"""
    )

    st.subheader(
        "Final Recommendation"
    )

    recommendation = f"""
Increase budget on {budget['best_platform']}.

Target {audience['gender']}
users using {audience['device']}
devices.

Expected ROAS uplift:
{budget['improvement_pct']}%.
"""

    if prediction["prediction"] == 1:

        recommendation += (
            "\n\nHigh conversion "
            "potential detected."
        )

    st.info(
        recommendation
    )
