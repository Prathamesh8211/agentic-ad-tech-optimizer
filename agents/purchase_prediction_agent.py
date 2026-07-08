import joblib
import pandas as pd


def get_conversion_prediction(spark):

    model = joblib.load(
        "ml/purchase_prediction_model.pkl"
    )

    silver_df = spark.read.parquet(
        "data/silver/silver_campaign_user"
    )

    sample_user = (
        silver_df.limit(1)
        .toPandas()
    )

    prediction_df = sample_user[
      [
        "user_age",
        "user_gender",
        "device_type",
        "user_platform_source",
        "ad_platform_source",
        "watch_duration",
        
        "hour_of_day",
        "user_clicked",
        
        
        "roas"
      ]
    ].copy()

    prediction_df["user_gender"] = (
        prediction_df["user_gender"]
        .map(
            {
                "Female": 0,
                "Male": 1
            }
        )
    )

    prediction_df["device_type"] = (
        prediction_df["device_type"]
        .map(
            {
                "Desktop": 0,
                "Mobile": 1,
                "Tablet": 2
            }
        )
    )

    prediction_df["user_platform_source"] = (
          prediction_df["user_platform_source"]
          .map(
          {
              "Facebook": 0,
              "Instagram": 1,
              "LinkedIn": 2,
              "Twitter": 3,
              "YouTube": 4
          }
       )
     )

    prediction_df["ad_platform_source"] = (
          prediction_df["ad_platform_source"]
          .map(
          {
              "Facebook": 0,
              "Instagram": 1,
              "LinkedIn": 2,
              "Twitter": 3,
              "YouTube": 4
          }
       )
    )

    

    probability = model.predict_proba(
        prediction_df
    )[0]

    THRESHOLD = 0.70

    prediction = (
	1
	if probability[1] >= THRESHOLD
	else 0
    )
    result = {
        "prediction":  prediction,
        
        "confidence": round(
            probability[prediction] * 100,
            2
        )
    }

    return result
