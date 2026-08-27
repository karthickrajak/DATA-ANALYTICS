import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier


# ============================================
# 1. LOAD DATA
# ============================================

df = pd.read_csv("data/logistics_data.csv")

print("Dataset Loaded")
print("Total records:", len(df))


# ============================================
# 2. FEATURES
# ============================================

features = [
    "Distance_KM",
    "Traffic_Level",
    "Weather",
    "Vehicle_Type",
    "Delivery_Priority",
    "Warehouse",
    "Customer_Location",
    "Estimated_Time_Min"
]

X = df[features]

y = df["Delivery_Status"].map({
    "On Time": 0,
    "Delayed": 1
})


# ============================================
# 3. COLUMN TYPES
# ============================================

categorical_features = [
    "Traffic_Level",
    "Weather",
    "Vehicle_Type",
    "Delivery_Priority",
    "Warehouse",
    "Customer_Location"
]

numeric_features = [
    "Distance_KM",
    "Estimated_Time_Min"
]


# ============================================
# 4. PREPROCESSING
# ============================================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        ),
        (
            "numeric",
            "passthrough",
            numeric_features
        )
    ]
)


# ============================================
# 5. RANDOM FOREST
# ============================================

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)


# ============================================
# 6. PIPELINE
# ============================================

pipeline = Pipeline(
    steps=[
        ("preprocessing", preprocessor),
        ("model", model)
    ]
)


# ============================================
# 7. TRAIN ON ALL DATA
# ============================================

print("\nTraining AI model on all 10,000 deliveries...")

pipeline.fit(X, y)

print("Training completed!")


# ============================================
# 8. PREDICT ALL DELIVERIES
# ============================================

predictions = pipeline.predict(X)

probabilities = pipeline.predict_proba(X)[:, 1]


# ============================================
# 9. CREATE AI OUTPUT
# ============================================

results = df.copy()

results["AI_Predicted_Status"] = [
    "Delayed" if x == 1 else "On Time"
    for x in predictions
]

results["AI_Delay_Probability"] = (
    probabilities * 100
).round(2)


# ============================================
# 10. RISK LEVEL
# ============================================

def risk_level(probability):

    if probability >= 80:
        return "Critical"

    elif probability >= 60:
        return "High"

    elif probability >= 40:
        return "Medium"

    else:
        return "Low"


results["AI_Risk_Level"] = (
    results["AI_Delay_Probability"]
    .apply(risk_level)
)


# ============================================
# 11. BUSINESS ACTION
# ============================================

def recommended_action(row):

    if row["AI_Risk_Level"] == "Critical":
        return "Immediate intervention"

    elif row["AI_Risk_Level"] == "High":
        return "Monitor closely"

    elif row["AI_Risk_Level"] == "Medium":
        return "Monitor"

    else:
        return "Normal delivery"


results["Recommended_Action"] = results.apply(
    recommended_action,
    axis=1
)


# ============================================
# 12. SAVE DATASET
# ============================================

output_file = "data/ai_delivery_predictions.csv"

results.to_csv(
    output_file,
    index=False
)


# ============================================
# 13. DISPLAY SUMMARY
# ============================================

print("\n========================================")
print("AI DELIVERY INTELLIGENCE")
print("========================================")

print("\nRisk Distribution:")

print(
    results["AI_Risk_Level"]
    .value_counts()
)


print("\nPredicted Status:")

print(
    results["AI_Predicted_Status"]
    .value_counts()
)


print("\nAverage Delay Probability:")

print(
    round(
        results["AI_Delay_Probability"].mean(),
        2
    ),
    "%"
)


print("\n========================================")
print("TOP 10 HIGH-RISK DELIVERIES")
print("========================================")

top_risk = results.sort_values(
    "AI_Delay_Probability",
    ascending=False
)

print(
    top_risk[
        [
            "Delivery_ID",
            "Warehouse",
            "Customer_Location",
            "Distance_KM",
            "Traffic_Level",
            "Weather",
            "AI_Delay_Probability",
            "AI_Risk_Level",
            "Recommended_Action"
        ]
    ].head(10).to_string(index=False)
)


print("\n========================================")
print("FILE CREATED")
print("========================================")

print(
    f"\nSaved successfully to: {output_file}"
)