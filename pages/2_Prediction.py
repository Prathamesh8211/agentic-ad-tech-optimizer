import random
import streamlit as st
import joblib
import pandas as pd


# ----------------------------------------
# Page Configuration
# ----------------------------------------

st.set_page_config(
    page_title="Purchase Prediction",
    page_icon="🎯",
    layout="wide"
)


# ----------------------------------------
# Load Model
# ----------------------------------------

@st.cache_resource
def load_model():
    return joblib.load(
        "ml/purchase_prediction_model.pkl"
    )


model = load_model()


# ----------------------------------------
# Demo Profiles
# ----------------------------------------

HIGH_INTENT = {
    "age": 34,
    "gender": "Male",
    "device": "Mobile",
    "watch_duration": 58,
    "user_clicked": 1,
    "roas": 15.8,
    "user_platform": "Instagram",
    "ad_platform": "YouTube",
    "hour": 20
}

AVERAGE_INTENT = {
    "age": 30,
    "gender": "Female",
    "device": "Mobile",
    "watch_duration": 24,
    "user_clicked": 1,
    "roas": 8.2,
    "user_platform": "Facebook",
    "ad_platform": "Instagram",
    "hour": 14
}

LOW_INTENT = {
    "age": 22,
    "gender": "Female",
    "device": "Desktop",
    "watch_duration": 0,
    "user_clicked": 0,
    "roas": 2.3,
    "user_platform": "Twitter",
    "ad_platform": "Facebook",
    "hour": 9
}


def random_profile():

    return {
        "age": random.randint(18, 65),
        "gender": random.choice(
            ["Male", "Female"]
        ),
        "device": random.choice(
            ["Desktop", "Mobile", "Tablet"]
        ),
        "watch_duration": random.randint(
            0,
            120
        ),
        "user_clicked": random.choice(
            [0, 1]
        ),
        "roas": round(
            random.uniform(1.0, 18.0),
            2
        ),
        "user_platform": random.choice(
            [
                "Facebook",
                "Instagram",
                "LinkedIn",
                "Twitter",
                "YouTube"
            ]
        ),
        "ad_platform": random.choice(
            [
                "Facebook",
                "Instagram",
                "LinkedIn",
                "Twitter",
                "YouTube"
            ]
        ),
        "hour": random.randint(
            0,
            23
        )
    }


# ----------------------------------------
# Session State
# ----------------------------------------

if "profile" not in st.session_state:

    st.session_state.profile = {
        "age": 30,
        "gender": "Male",
        "device": "Mobile",
        "watch_duration": 0,
        "user_clicked": 0,
        "roas": 10.0,
        "user_platform": "Facebook",
        "ad_platform": "Facebook",
        "hour": 12
    }


# ----------------------------------------
# Header
# ----------------------------------------

st.title("🎯 Purchase Prediction")

st.markdown(
"""
Predict whether a user is likely to convert
using the trained Machine Learning model.
"""
)

st.divider()

st.subheader("🎯 Demo Profiles")

c1, c2, c3, c4 = st.columns(4)

if c1.button("🟢 High Intent"):

    st.session_state.profile = HIGH_INTENT

if c2.button("🟡 Average"):

    st.session_state.profile = AVERAGE_INTENT

if c3.button("🔴 Low Intent"):

    st.session_state.profile = LOW_INTENT

if c4.button("🎲 Random User"):

    st.session_state.profile = random_profile()


profile = st.session_state.profile

st.divider()

st.subheader("User Details")


left, right = st.columns(2)


with left:

    age = st.number_input(
        "Age",
        min_value=18,
        max_value=65,
        value=profile["age"]
    )

    gender = st.selectbox(
        "Gender",
        ["Female", "Male"],
        index=0 if profile["gender"] == "Female" else 1
    )

    device = st.selectbox(
        "Device",
        [
            "Desktop",
            "Mobile",
            "Tablet"
        ],
        index=[
            "Desktop",
            "Mobile",
            "Tablet"
        ].index(profile["device"])
    )

    user_platform = st.selectbox(
        "User Platform",
        [
            "Facebook",
            "Instagram",
            "LinkedIn",
            "Twitter",
            "YouTube"
        ],
        index=[
            "Facebook",
            "Instagram",
            "LinkedIn",
            "Twitter",
            "YouTube"
        ].index(profile["user_platform"])
    )


with right:

    ad_platform = st.selectbox(
        "Ad Platform",
        [
            "Facebook",
            "Instagram",
            "LinkedIn",
            "Twitter",
            "YouTube"
        ],
        index=[
            "Facebook",
            "Instagram",
            "LinkedIn",
            "Twitter",
            "YouTube"
        ].index(profile["ad_platform"])
    )

    watch_duration = st.number_input(
        "Watch Duration",
        min_value=0,
        max_value=120,
        value=profile["watch_duration"]
    )

    hour_of_day = st.slider(
        "Hour Of Day",
        0,
        23,
        profile["hour"]
    )

    user_clicked = st.selectbox(
        "User Clicked",
        [0, 1],
        index=profile["user_clicked"]
    )


roas = st.slider(
    "ROAS",
    0.0,
    20.0,
    float(profile["roas"]),
    0.1
)

st.divider()

# ----------------------------------------
# Prediction
# ----------------------------------------

if st.button(
    "🚀 Predict Conversion",
    use_container_width=True
):

    prediction_df = pd.DataFrame(
        [
            {
                "user_age": age,
                "user_gender":
                    1 if gender == "Male"
                    else 0,

                "device_type":
                    {
                        "Desktop": 0,
                        "Mobile": 1,
                        "Tablet": 2
                    }[device],

                "user_platform_source":
                    {
                        "Facebook": 0,
                        "Instagram": 1,
                        "LinkedIn": 2,
                        "Twitter": 3,
                        "YouTube": 4
                    }[user_platform],

                "ad_platform_source":
                    {
                        "Facebook": 0,
                        "Instagram": 1,
                        "LinkedIn": 2,
                        "Twitter": 3,
                        "YouTube": 4
                    }[ad_platform],

                "watch_duration":
                    watch_duration,

                "hour_of_day":
                    hour_of_day,

                "user_clicked":
                    user_clicked,

                "roas":
                    roas
            }
        ]
    )

    probability = model.predict_proba(
        prediction_df
    )[0]
   
    st.write(probability)

    THRESHOLD = 0.70

    prediction = (
        1
        if probability[1] >= THRESHOLD
        else 0
    )
    
    convert_prob = round(
	probability[1] * 100,
	2
      )
    not_convert_prob = round(
	probability[0] * 100,
	2
      )


    

    st.divider()

    c1, c2 = st.columns(2)

    if prediction == 1:

        c1.success("✅ WILL CONVERT")

    else:

        c1.error("❌ WILL NOT CONVERT")

  

    c2.metric(
        "Expected ROAS",
        f"{roas:.2f}"
    )

    

    st.subheader("📊 Business Recommendation")

    if prediction == 1:

        st.success(
            """
### Recommended Action

✅ High conversion potential detected.

• Increase campaign budget.

• Target this audience aggressively.

• Consider increasing bid amount.

• Expected ROAS is attractive.
"""
        )

    else:

        st.warning(
            """
### Recommended Action

⚠ Low conversion probability.

• Reduce campaign spending.

• Try a different audience.

• Improve creative quality.

• Consider remarketing.
"""
        )
    prob_yes = round(
	probability[1] * 100,
	2
    )
    prob_no = round(
	probability[0] * 100,
	2
    )


    st.subheader("📈 Prediction Probability")
    left,right = st.columns(2)
    left.metric(
	"will convert",
	f"{prob_yes:.2f} %"
     )

    right.metric(
	"will not Convert",
	f"{prob_no:.2f} %"
     )
    

    

    st.subheader("🔍 Model Inputs")

    st.dataframe(
        prediction_df,
        use_container_width=True
    )
