import pandas as pd
import numpy as np
import joblib

# ============================================================
# FUTURESIGNAL AI
# LIVE FUTURE RISK PREDICTION ENGINE
# ============================================================

DATA_PATH = "data/processed/hospital_features.csv"
MODEL_PATH = "models/future_risk_model.joblib"


print("=" * 70)
print("FUTURESIGNAL AI - LIVE PREDICTION ENGINE")
print("=" * 70)


# ------------------------------------------------------------
# 1. LOAD MODEL
# ------------------------------------------------------------

package = joblib.load(MODEL_PATH)

model = package["model"]
imputer = package["imputer"]
feature_columns = package["features"]

print("\nAI model loaded successfully.")


# ------------------------------------------------------------
# 2. LOAD HOSPITAL DATA
# ------------------------------------------------------------

df = pd.read_csv(DATA_PATH)

df["date"] = pd.to_datetime(df["date"])

df = df.sort_values("date").reset_index(drop=True)

print(f"Hospital records loaded: {len(df)}")


# ------------------------------------------------------------
# 3. GET LATEST HOSPITAL RECORD
# ------------------------------------------------------------

latest = df.iloc[-1:]

latest_date = latest["date"].iloc[0]

print(f"\nPrediction date: {latest_date.date()}")


# ------------------------------------------------------------
# 4. PREPARE FEATURES
# ------------------------------------------------------------

X = latest[feature_columns]

X = X.replace(
    [np.inf, -np.inf],
    np.nan
)

X = imputer.transform(X)


# ------------------------------------------------------------
# 5. PREDICT FUTURE RISK
# ------------------------------------------------------------

risk_probability = model.predict_proba(X)[0][1]

risk_percentage = risk_probability * 100


# ------------------------------------------------------------
# 6. RISK LEVEL
# ------------------------------------------------------------

if risk_percentage >= 75:

    risk_level = "CRITICAL"

elif risk_percentage >= 50:

    risk_level = "HIGH"

elif risk_percentage >= 30:

    risk_level = "MODERATE"

else:

    risk_level = "LOW"


# ------------------------------------------------------------
# 7. CURRENT HOSPITAL METRICS
# ------------------------------------------------------------

bed_occupancy = latest["bed_occupancy_rate"].iloc[0]

icu_occupancy = latest["icu_occupancy_rate"].iloc[0]

nurse_workload = latest["nurse_workload"].iloc[0]

doctor_workload = latest["doctor_workload"].iloc[0]

emergency_admissions = latest[
    "emergency_admissions"
].iloc[0]

ventilator_utilization = latest[
    "ventilator_utilization"
].iloc[0]

average_wait_time = latest[
    "average_wait_time"
].iloc[0]

medicine_stock = latest[
    "medicine_closing_stock"
].iloc[0]


# ------------------------------------------------------------
# 8. SIGNAL DETECTION
# ------------------------------------------------------------

signals = []


if bed_occupancy >= 90:

    signals.append(
        "High hospital bed occupancy"
    )


if icu_occupancy >= 80:

    signals.append(
        "Elevated ICU occupancy"
    )


if nurse_workload >= 4:

    signals.append(
        "High nurse workload"
    )


if doctor_workload >= 15:

    signals.append(
        "High doctor workload"
    )


if emergency_admissions >= 100:

    signals.append(
        "High emergency admission volume"
    )


if ventilator_utilization >= 70:

    signals.append(
        "High ventilator utilization"
    )


if average_wait_time >= 60:

    signals.append(
        "Long patient waiting time"
    )


if medicine_stock <= 1200:

    signals.append(
        "Low medicine stock"
    )


# ------------------------------------------------------------
# 9. IF NO SIGNALS
# ------------------------------------------------------------

if not signals:

    signals.append(
        "No major operational warning signals detected"
    )


# ------------------------------------------------------------
# 10. DISPLAY RESULT
# ------------------------------------------------------------

print("\n" + "=" * 70)

print("FUTURE RISK PREDICTION")

print("=" * 70)

print(
    f"\nFuture Risk Probability : "
    f"{risk_percentage:.2f}%"
)

print(
    f"Future Risk Level       : "
    f"{risk_level}"
)

print(
    "Prediction Horizon      : "
    "7 Days"
)


print("\n" + "-" * 70)

print("CURRENT HOSPITAL STATUS")

print("-" * 70)

print(
    f"Bed Occupancy           : "
    f"{bed_occupancy:.2f}%"
)

print(
    f"ICU Occupancy           : "
    f"{icu_occupancy:.2f}%"
)

print(
    f"Nurse Workload          : "
    f"{nurse_workload:.2f}"
)

print(
    f"Doctor Workload         : "
    f"{doctor_workload:.2f}"
)

print(
    f"Emergency Admissions    : "
    f"{emergency_admissions}"
)

print(
    f"Ventilator Utilization  : "
    f"{ventilator_utilization:.2f}%"
)

print(
    f"Average Wait Time       : "
    f"{average_wait_time:.2f} minutes"
)

print(
    f"Medicine Closing Stock  : "
    f"{medicine_stock}"
)


print("\n" + "-" * 70)

print("DETECTED SIGNALS")

print("-" * 70)

for index, signal in enumerate(
    signals,
    start=1
):

    print(
        f"{index}. {signal}"
    )


print("\n" + "=" * 70)

print("PREDICTION ENGINE COMPLETED")

print("=" * 70)