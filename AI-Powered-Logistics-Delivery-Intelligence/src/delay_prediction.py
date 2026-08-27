import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# ============================================
# 1. LOAD DATA
# ============================================

df = pd.read_csv("data/logistics_data.csv")

print("Dataset Loaded")
print("Shape:", df.shape)


# ============================================
# 2. SELECT FEATURES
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

y = (
    df["Delivery_Status"]
    .map({
        "On Time": 0,
        "Delayed": 1
    })
)


# ============================================
# 3. IDENTIFY COLUMN TYPES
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
# 5. RANDOM FOREST MODEL
# ============================================

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)


# ============================================
# 6. CREATE PIPELINE
# ============================================

pipeline = Pipeline(
    steps=[
        ("preprocessing", preprocessor),
        ("model", model)
    ]
)


# ============================================
# 7. TRAIN / TEST SPLIT
# ============================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))


# ============================================
# 8. TRAIN MODEL
# ============================================

print("\nTraining Random Forest model...")

pipeline.fit(X_train, y_train)

print("Model training completed!")


# ============================================
# 9. PREDICTION
# ============================================

y_pred = pipeline.predict(X_test)


# ============================================
# 10. MODEL EVALUATION
# ============================================

accuracy = accuracy_score(y_test, y_pred)

print("\n================================")
print("MODEL PERFORMANCE")
print("================================")

print("Accuracy:", round(accuracy * 100, 2), "%")


print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        target_names=["On Time", "Delayed"]
    )
)


print("\nConfusion Matrix:")

cm = confusion_matrix(y_test, y_pred)

print(cm)


# ============================================
# 11. FEATURE IMPORTANCE
# ============================================

feature_names = (
    pipeline
    .named_steps["preprocessing"]
    .named_transformers_["categorical"]
    .get_feature_names_out(categorical_features)
)

all_feature_names = list(feature_names) + numeric_features

importances = (
    pipeline
    .named_steps["model"]
    .feature_importances_
)

feature_importance = pd.DataFrame({
    "Feature": all_feature_names,
    "Importance": importances
})

feature_importance = feature_importance.sort_values(
    by="Importance",
    ascending=False
)


print("\n================================")
print("TOP FEATURES")
print("================================")

print(
    feature_importance.head(15).to_string(index=False)
)