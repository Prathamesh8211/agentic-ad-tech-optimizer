import streamlit as st
from pyspark.sql import SparkSession

from agents.budget_optimization import (
    get_budget_recommendation
)

from agents.audience_targeting_agent import (
    get_audience_recommendation
)


@st.cache_resource
def get_spark():

    return (
        SparkSession.builder
        .appName("Streamlit Dashboard")
        .getOrCreate()
    )


spark = get_spark()

budget = get_budget_recommendation(
    spark
)

audience = get_audience_recommendation(
    spark
)

st.title("📊 Executive Dashboard")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Best Platform",
        budget["best_platform"]
    )

with col2:

    st.metric(
        "Best ROAS",
        round(
            budget["best_roas"],
            2
        )
    )

col3, col4 = st.columns(2)

with col3:

    st.metric(
        "Best Audience",
        f"{audience['gender']} | "
        f"{audience['device']} | "
        f"{audience['age']}"
    )

with col4:

    st.metric(
        "ROAS Improvement %",
        budget["improvement_pct"]
    )

st.divider()

st.subheader("Audience Recommendation")

st.write(
    f"""
    Target **{audience['gender']}**
    users on **{audience['device']}**
    devices around age **{audience['age']}**.
    """
)

st.subheader("Budget Recommendation")

st.write(
    f"""
    Increase spend on
    **{budget['best_platform']}**.

    Expected ROAS improvement:
    **{budget['improvement_pct']}%**
    """
)
