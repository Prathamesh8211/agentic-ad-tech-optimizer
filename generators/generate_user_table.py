import pandas as pd
import numpy as np
import random
import uuid
from datetime import datetime, timedelta

from faker import Faker

fake = Faker()
ad_df = pd.read_csv("data/raw/ad_table.csv")

print("Ads Loaded:", len(ad_df))
print(ad_df[["ad_reference_id"]].head())


AGE_GROUPS = [
    (18, 24),
    (25, 34),
    (35, 44),
    (45, 54),
    (55, 65)
]

GENDERS = [
    "Male",
    "Female"
]

DEVICES = [
    "Mobile",
    "Desktop",
    "Tablet"
]

COUNTRIES = [
    "India"
]

CITIES = [
    "Mumbai",
    "Delhi",
    "Bangalore",
    "Hyderabad",
    "Pune",
    "Chennai",
    "Kolkata",
    "Ahmedabad"
]

print("USER_TABLE generator initialized")




records = []
for i in range(1, 500001):
    selected_ad = ad_df.sample(1).iloc[0]

    ad_reference_id = selected_ad["ad_reference_id"]

    ad_type = selected_ad["ad_type"]

    video_length = selected_ad["ad_video_length"]

    if ad_type == "Video" and pd.notna(video_length):
        watch_duration = random.randint(
           0,
           int(video_length)
       )
    else:
       watch_duration = 0


    start_date = datetime(2024, 1, 1)
    end_date = datetime(2025, 12, 31)
    random_days = random.randint(
      0,
    (end_date - start_date).days
    )   

    random_hours = random.randint(0, 23)

    timestamp = (
        start_date
        + timedelta(days=random_days, hours=random_hours)
    )   

    hour_of_day = timestamp.hour

    day_of_week = timestamp.strftime("%A")


    sample_user = {
        "user_id": f"U_{i:06d}",
        "session_id": str(uuid.uuid4()),
        "ad_reference_id": ad_reference_id,
        "user_age": random.randint(18, 65),
        "user_gender": random.choice(GENDERS),
        "device_type": random.choice(DEVICES),
        "platform_source": random.choice(
            ad_df["platform_source"].tolist()
        ),
        "watch_duration": watch_duration,
        "user_clicked": random.choice([0, 1]),
        "city": random.choice(CITIES),
        "country": "India",
        "timestamp": timestamp,
        "hour_of_day": hour_of_day,
        "day_of_week": day_of_week,
    }


# print("\nSelected Ad Type:", ad_type)
# print("Video Length:", video_length)
# print("watch duration: ",watch_duration)

    records.append(sample_user)

df = pd.DataFrame(records)

print(df.head())

print("\nTotal Users:", len(df))

output_path = "data/raw/user_table.csv"

df.to_csv(output_path, index=False)

print(f"\nCSV saved to: {output_path}")
