import streamlit as st
import pandas as pd
import plotly.express as px
from pyspark.sql import SparkSession


@st.cache_resource
def get_spark():

    return (
        SparkSession.builder
        .appName("Analytics Dashboard")
        .getOrCreate()
    )


spark = get_spark()

st.title("📈 Analytics Dashboard")

# -----------------------
# Load Gold Data
# -----------------------

platform_df = (
    spark.read.parquet(
        "data/gold/gold_platform_performance"
    )
    .toPandas()
)

demographic_df = (
    spark.read.parquet(
        "data/gold/gold_demographic_performance"
    )
    .toPandas()
)

# -----------------------
# Revenue by Platform
# -----------------------

st.subheader(
    "Revenue by Platform"
)

fig = px.bar(
    platform_df,
    x="ad_platform_source",
    y="total_revenue",
    title="Revenue by Platform"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# -----------------------
# ROAS by Platform
# -----------------------

st.subheader(
    "ROAS by Platform"
)

fig = px.bar(
    platform_df,
    x="ad_platform_source",
    y="avg_roas",
    title="ROAS by Platform"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# -----------------------
# CTR by Platform
# -----------------------

st.subheader(
    "CTR by Platform"
)

fig = px.bar(
    platform_df,
    x="ad_platform_source",
    y="avg_ctr",
    title="CTR by Platform"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# -----------------------
# Top Audience Segments
# -----------------------

st.subheader(
    "Top Audience Segments"
)

top_segments = (
    demographic_df
    .sort_values(
        "avg_roas",
        ascending=False
    )
    .head(10)
)

fig = px.bar(
    top_segments,
    x="user_age",
    y="avg_roas",
    color="user_gender",
    hover_data=["device_type"],
    title="Top Performing Audience Segments"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# -----------------------
# Raw Tables
# -----------------------

st.subheader(
    "Platform Performance"
)

st.dataframe(
    platform_df
)

st.subheader(
    "Demographic Performance"
)

st.dataframe(
    demographic_df.head(20)
)
