import pandas as pd
import numpy as np

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    roc_auc_score,
    accuracy_score
)
from sklearn.impute import SimpleImputer
import joblib


# ============================================================
# FUTURESIGNAL AI
# FUTURE HIGH-RISK PREDICTION MODEL
# ============================================================

INPUT_PATH = "data/processed/hospital_features.csv"
MODEL_PATH = "models/future_risk_model.joblib"

print("=" * 70)
print("FUTURESIGNAL AI - FUTURE RISK MODEL")
print("=" * 70)


# ------------------------------------------------------------
# 1. LOAD DATA
# ------------------------------------------------------------

df = pd.read_csv(INPUT_PATH)

df["date"] = pd.to_datetime(df["date"])

df = df.sort_values("date").reset_index(drop=True)

print(f"\nDataset rows: {len(df)}")


# ------------------------------------------------------------
# 2. TARGET
# ------------------------------------------------------------

TARGET = "future_high_risk_7d"


# ------------------------------------------------------------
# 3. FEATURES
# ------------------------------------------------------------

excluded_columns = [
    "date",
    "day_of_week",
    "future_risk_score",
    "future_risk_level",
    "future_risk_score_7d",
    "future_risk_level_7d",
    "future_high_risk_7d",
    "future_critical_risk_7d",
]


feature_columns = [
    column
    for column in df.columns
    if column not in excluded_columns
]


X = df[feature_columns]

y = df[TARGET].astype(int)


# ------------------------------------------------------------
# 4. REMOVE ANY REMAINING INVALID VALUES
# ------------------------------------------------------------

X = X.replace(
    [np.inf, -np.inf],
    np.nan
)


# ------------------------------------------------------------
# 5. TIME-BASED TRAIN / TEST SPLIT
# ------------------------------------------------------------

split_index = int(
    len(df) * 0.80
)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]


print("\nTraining rows:", len(X_train))
print("Testing rows :", len(X_test))


# ------------------------------------------------------------
# 6. IMPUTE MISSING VALUES
# ------------------------------------------------------------

imputer = SimpleImputer(
    strategy="median"
)

X_train = imputer.fit_transform(X_train)

X_test = imputer.transform(X_test)


# ------------------------------------------------------------
# 7. RANDOM FOREST
# ------------------------------------------------------------

model = RandomForestClassifier(
    n_estimators=300,
    max_depth=10,
    min_samples_split=10,
    min_samples_leaf=4,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)


print("\nTraining Future Risk AI model...")

model.fit(
    X_train,
    y_train
)


# ------------------------------------------------------------
# 8. PREDICTIONS
# ------------------------------------------------------------

predictions = model.predict(
    X_test
)

probabilities = model.predict_proba(
    X_test
)[:, 1]


# ------------------------------------------------------------
# 9. EVALUATION
# ------------------------------------------------------------

accuracy = accuracy_score(
    y_test,
    predictions
)

roc_auc = roc_auc_score(
    y_test,
    probabilities
)


print("\n" + "=" * 70)
print("MODEL PERFORMANCE")
print("=" * 70)

print(f"\nAccuracy : {accuracy:.3f}")
print(f"ROC-AUC  : {roc_auc:.3f}")


print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions,
        target_names=[
            "Normal",
            "Future High Risk"
        ]
    )
)


print("\nConfusion Matrix:")
print(
    confusion_matrix(
        y_test,
        predictions
    )
)


# ------------------------------------------------------------
# 10. FEATURE IMPORTANCE
# ------------------------------------------------------------

importance = pd.DataFrame({
    "feature": feature_columns,
    "importance": model.feature_importances_
})

importance = importance.sort_values(
    "importance",
    ascending=False
)


print("\nTop 15 Risk Drivers:")
print(
    importance.head(15)
    .to_string(index=False)
)


# ------------------------------------------------------------
# 11. SAVE MODEL
# ------------------------------------------------------------

model_package = {
    "model": model,
    "imputer": imputer,
    "features": feature_columns
}

joblib.dump(
    model_package,
    MODEL_PATH
)


print("\nModel saved:")
print(MODEL_PATH)

print("\n" + "=" * 70)
print("FUTURESIGNAL AI MODEL TRAINING COMPLETED")
print("=" * 70)