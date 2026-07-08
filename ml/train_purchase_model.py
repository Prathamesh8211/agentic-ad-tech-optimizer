from pyspark.sql import SparkSession
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix
import joblib
from imblearn.over_sampling import SMOTE

spark = (
    SparkSession.builder
    .appName("Purchase Prediction Model")
    .getOrCreate()
)

df = spark.read.parquet(
    "data/silver/silver_campaign_user"
)

print("Records:", df.count())

print(df.columns)

print("\nTarget Distribution")

df.groupBy(
    "is_converted"
).count().show()

print("\nConverting To Pandas...")

pdf = df.toPandas()

print(
    "Pandas Shape:",
    pdf.shape
)

# Select Features
model_df = pdf[
    [
        "user_age",
        "user_gender",
        "device_type",
        "user_platform_source",
        "ad_platform_source",
        "watch_duration",
        "hour_of_day",
        "user_clicked",
        "roas",
        "is_converted"
    ]
]

print("\nModel Dataset Shape:")
print(model_df.shape)



print("\nColumns Used:")
print(model_df.columns)


# Encode categorical columns

gender_encoder = LabelEncoder()
device_encoder = LabelEncoder()
user_platform_encoder = LabelEncoder()
ad_platform_encoder = LabelEncoder()


model_df["user_gender"] = gender_encoder.fit_transform(
    model_df["user_gender"]
)

model_df["device_type"] = device_encoder.fit_transform(
    model_df["device_type"]
)

model_df["user_platform_source"] = (
    user_platform_encoder.fit_transform(
        model_df["user_platform_source"]
    )
)

model_df["ad_platform_source"] = (
    ad_platform_encoder.fit_transform(
        model_df["ad_platform_source"]
    )
)

print("\nEncoded Dataset Sample:")

print(
    model_df.head()
)
print("\nClass Distribution:")

print(
    model_df["is_converted"]
    .value_counts()
)

# Features and Target

X = model_df.drop(
    columns=["is_converted"]
)
print(X.columns.tolist())

print("\nFeatures Used:")

print(
    X.columns.tolist()
)

y = model_df["is_converted"]

print("\nFeature Shape:", X.shape)
print("Target Shape:", y.shape)


# Train Test Split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

smote = SMOTE(
    random_state=42
)

X_train, y_train = smote.fit_resample(
    X_train,
    y_train
)

print("\nAfter SMOTE:")

print(
    y_train.value_counts()
)

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))


# Random Forest

model = RandomForestClassifier(
    n_estimators=300,
    max_depth=15,
    min_samples_leaf=5,
    random_state=42,
    n_jobs=-1
)

model.fit(
    X_train,
    y_train
)



probabilities = model.predict_proba(
    X_test
)[:, 1]

THRESHOLD = 0.70
predictions = (probabilities >= THRESHOLD ).astype(int)

accuracy = accuracy_score(
    y_test,
    predictions
)

roc_auc = roc_auc_score(
    y_test,
    probabilities
)

print(
    "\nModel Accuracy:",
    round(accuracy * 100, 2),
    "%"
)

print(
    "ROC-AUC Score:",
    round(roc_auc, 4)
)

cm = confusion_matrix(
    y_test,
    predictions
)

print("\nConfusion Matrix:")
print(cm)

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions
    )
)

joblib.dump(
    model,
    "ml/purchase_prediction_model.pkl"
)

print(
    "\nModel Saved Successfully"
)

spark.stop()
