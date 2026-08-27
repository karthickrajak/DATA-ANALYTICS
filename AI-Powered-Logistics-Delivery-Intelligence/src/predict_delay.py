import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier


# ============================================
# 1. LOAD DATA
# ============================================

df = pd.read_csv("data/logistics_data.csv")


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
# 5. MODEL
# ============================================

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)


pipeline = Pipeline(
    steps=[
        ("preprocessing", preprocessor),
        ("model", model)
    ]
)


# ============================================
# 6. TRAIN MODEL
# ============================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

pipeline.fit(X_train, y_train)


# ============================================
# 7. PREDICT PROBABILITY
# ============================================

probabilities = pipeline.predict_proba(X_test)[:, 1]

predictions = pipeline.predict(X_test)


# ============================================
# 8. CREATE RESULTS
# ============================================

results = df.loc[
    X_test.index,
    [
        "Delivery_ID",
        "Order_Date",
        "Warehouse",
        "Customer_Location",
        "Distance_KM",
        "Traffic_Level",
        "Weather",
        "Vehicle_Type",
        "Delivery_Priority",
        "Estimated_Time_Min"
    ]
].copy()


results["Actual_Status"] = y_test.map({
    0: "On Time",
    1: "Delayed"
})

results["Predicted_Status"] = [
    "Delayed" if x == 1 else "On Time"
    for x in predictions
]

results["Delay_Probability"] = (
    probabilities * 100
).round(2)


# ============================================
# 9. RISK LEVEL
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


results["Risk_Level"] = results[
    "Delay_Probability"
].apply(risk_level)


# ============================================
# 10. SORT BY RISK
# ============================================

results = results.sort_values(
    by="Delay_Probability",
    ascending=False
)


# ============================================
# 11. SAVE RESULTS
# ============================================

results.to_csv(
    "data/delay_predictions.csv",
    index=False
)


# ============================================
# 12. DISPLAY RESULTS
# ============================================

print("\n================================")
print("TOP 20 HIGH-RISK DELIVERIES")
print("================================")

print(
    results.head(20).to_string(index=False)
)


print("\n================================")
print("RISK DISTRIBUTION")
print("================================")

print(
    results["Risk_Level"].value_counts()
)


print("\nPrediction file created successfully!")

print(
    "\nSaved to: data/delay_predictions.csv"
)