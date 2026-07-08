import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()
records = []

AD_CATEGORIES = [
    "Technology",
    "Education",
    "Finance",
    "Healthcare",
    "Travel",
    "Fashion",
    "Gaming",
    "Food",
    "RealEstate",
    "Automobile"
]

AD_TYPES = [
    "Video",
    "Image",
    "Text",
    "Carousel"
]

PLATFORMS = [
    "Google",
    "Facebook",
    "Instagram",
    "YouTube",
    "LinkedIn"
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

campaign_ids = [f"CMP_{i:04d}" for i in range(1, 101)]

#print("Total Campaigns:", len(campaign_ids))
#print(campaign_ids[:10])

import random

ad_type = random.choice(AD_TYPES)

# Video length only for video ads
video_length = random.choice([15, 30, 60, 90, 120]) if ad_type == "Video" else None

# Generate business metrics
impressions = random.randint(1000, 100000)

# CTR between 1% and 8%
ctr = random.uniform(0.01, 0.08)

clicks = int(impressions * ctr)

# Conversions between 2% and 15% of clicks
conversion_rate = random.uniform(0.02, 0.15)

approved_conversions = int(clicks * conversion_rate)

# CPC between ₹5 and ₹100
cpc = round(random.uniform(5, 100), 2)

# Cost calculation
ad_cost = round(clicks * cpc, 2)

# Revenue generated per conversion
avg_order_value = random.randint(500, 10000)

revenue_generated = approved_conversions * avg_order_value

for i in range(1, 1001):

    ad_type = random.choice(AD_TYPES)

    video_length = random.choice(
        [15, 30, 60, 90, 120]
    ) if ad_type == "Video" else None

    impressions = random.randint(1000, 100000)

    ctr = random.uniform(0.01, 0.08)
    clicks = int(impressions * ctr)

    conversion_rate = random.uniform(0.02, 0.15)
    approved_conversions = int(clicks * conversion_rate)

    cpc = round(random.uniform(5, 100), 2)

    ad_cost = round(clicks * cpc, 2)

    avg_order_value = random.randint(500, 10000)

    revenue_generated = approved_conversions * avg_order_value

    start_date = datetime(2024, 1, 1)
    end_date = datetime(2025, 12, 31)

    random_days = random.randint(
        0,
    (end_date - start_date).days
    )   

    ad_date = (
    start_date + timedelta(days=random_days)
    ).strftime("%Y-%m-%d")

    records.append({
        "ad_reference_id": f"AD_{i:05d}",
        "campaign_id": random.choice(campaign_ids),
        "ad_category": random.choice(AD_CATEGORIES),
        "ad_type": ad_type,
        "ad_video_length": video_length,
        "platform_source": random.choice(PLATFORMS),
        "location": random.choice(CITIES),
        "impressions": impressions,
        "clicks": clicks,
        "approved_conversions": approved_conversions,
        "cpc": cpc,
        "ad_cost": ad_cost,
        "revenue_generated": revenue_generated,
        "ad_date": ad_date
    })

df = pd.DataFrame(records)

print(df.head())
print("\nTotal Records:", len(df))

output_path = "data/raw/ad_table.csv"

df.to_csv(output_path, index=False)

print(f"\nCSV saved to: {output_path}")
