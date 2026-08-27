import pandas as pd
import numpy as np

# ============================================================
# FUTURESIGNAL AI
# Future Risk Feature Engineering
# ============================================================

INPUT_PATH = "data/raw/hospital_daily_data.csv"
OUTPUT_PATH = "data/processed/hospital_features.csv"

print("=" * 70)
print("FUTURESIGNAL AI - FEATURE ENGINEERING")
print("=" * 70)

# ------------------------------------------------------------
# 1. LOAD DATA
# ------------------------------------------------------------

df = pd.read_csv(INPUT_PATH)

df["date"] = pd.to_datetime(df["date"])

df = df.sort_values("date").reset_index(drop=True)

print(f"\nInput rows: {len(df)}")
print(f"Input columns: {len(df.columns)}")


# ------------------------------------------------------------
# 2. TIME FEATURES
# ------------------------------------------------------------

df["day_of_week_num"] = df["date"].dt.dayofweek

df["month_num"] = df["date"].dt.month

df["is_month_start"] = (
    df["date"].dt.is_month_start.astype(int)
)

df["is_month_end"] = (
    df["date"].dt.is_month_end.astype(int)
)


# ------------------------------------------------------------
# 3. ROLLING HOSPITAL SIGNALS
# ------------------------------------------------------------

signal_columns = [
    "emergency_admissions",
    "occupied_beds",
    "bed_occupancy_rate",
    "occupied_icu_beds",
    "icu_occupancy_rate",
    "nurse_workload",
    "doctor_workload",
    "ventilator_utilization",
    "medicine_consumption",
    "average_wait_time",
]

for column in signal_columns:

    df[f"{column}_7d_avg"] = (
        df[column]
        .rolling(window=7, min_periods=3)
        .mean()
    )

    df[f"{column}_14d_avg"] = (
        df[column]
        .rolling(window=14, min_periods=5)
        .mean()
    )


# ------------------------------------------------------------
# 4. TREND FEATURES
# ------------------------------------------------------------

df["emergency_7d_change"] = (
    df["emergency_admissions"]
    - df["emergency_admissions_7d_avg"]
)

df["bed_occupancy_7d_change"] = (
    df["bed_occupancy_rate"]
    - df["bed_occupancy_rate_7d_avg"]
)

df["icu_occupancy_7d_change"] = (
    df["icu_occupancy_rate"]
    - df["icu_occupancy_rate_7d_avg"]
)

df["nurse_workload_7d_change"] = (
    df["nurse_workload"]
    - df["nurse_workload_7d_avg"]
)

df["wait_time_7d_change"] = (
    df["average_wait_time"]
    - df["average_wait_time_7d_avg"]
)


# ------------------------------------------------------------
# 5. RESOURCE PRESSURE FEATURES
# ------------------------------------------------------------

df["available_beds"] = (
    df["total_beds"]
    - df["occupied_beds"]
)

df["available_icu_beds"] = (
    df["icu_beds"]
    - df["occupied_icu_beds"]
)

df["available_ventilators"] = (
    df["ventilators"]
    - df["ventilators_in_use"]
)

df["staff_to_patient_ratio"] = np.round(
    (
        df["doctors_available"]
        + df["nurses_available"]
    )
    / df["occupied_beds"],
    3
)


# ------------------------------------------------------------
# 6. RESOURCE PRESSURE SCORE
# ------------------------------------------------------------

df["resource_pressure_score"] = np.round(
    (
        df["bed_occupancy_rate"] * 0.30
        + df["icu_occupancy_rate"] * 0.30
        + df["ventilator_utilization"] * 0.15
        + df["nurse_workload"] * 5 * 0.15
        + df["average_wait_time"] / 2 * 0.10
    ),
    2
)

df["resource_pressure_score"] = (
    df["resource_pressure_score"]
    .clip(0, 100)
)


# ------------------------------------------------------------
# 7. FUTURE TARGET
# ------------------------------------------------------------
#
# IMPORTANT:
# We shift the risk into the FUTURE.
#
# Today's features -> predict risk 7 days later.
#

df["future_risk_score_7d"] = (
    df["future_risk_score"].shift(-7)
)

df["future_risk_level_7d"] = (
    df["future_risk_level"].shift(-7)
)


# ------------------------------------------------------------
# 8. FUTURE HIGH-RISK TARGET
# ------------------------------------------------------------

df["future_high_risk_7d"] = (
    df["future_risk_score_7d"] >= 50
).astype("Int64")


# ------------------------------------------------------------
# 9. FUTURE CRITICAL TARGET
# ------------------------------------------------------------

df["future_critical_risk_7d"] = (
    df["future_risk_score_7d"] >= 75
).astype("Int64")


# ------------------------------------------------------------
# 10. REMOVE LAST 7 DAYS
# ------------------------------------------------------------
#
# There is no known future target for the final 7 records.
#

df = df.iloc[:-7].copy()


# ------------------------------------------------------------
# 11. HANDLE ROLLING NA VALUES
# ------------------------------------------------------------

df = df.dropna().reset_index(drop=True)


# ------------------------------------------------------------
# 12. SAVE FEATURE DATASET
# ------------------------------------------------------------

df.to_csv(
    OUTPUT_PATH,
    index=False
)


# ------------------------------------------------------------
# 13. SUMMARY
# ------------------------------------------------------------

print("\nFeature engineering completed.")

print(f"\nOutput rows    : {len(df)}")
print(f"Output columns : {len(df.columns)}")
print(f"Output file    : {OUTPUT_PATH}")

print("\nFuture High-Risk distribution:")

print(
    df["future_high_risk_7d"]
    .value_counts()
    .sort_index()
)

print("\nFuture Critical-Risk distribution:")

print(
    df["future_critical_risk_7d"]
    .value_counts()
    .sort_index()
)

print("\nFutureSignal feature preview:")

preview_columns = [
    "date",
    "bed_occupancy_rate",
    "icu_occupancy_rate",
    "nurse_workload",
    "resource_pressure_score",
    "future_risk_score_7d",
    "future_risk_level_7d",
    "future_high_risk_7d",
]

print(
    df[preview_columns]
    .head(10)
    .to_string(index=False)
)

print("\n" + "=" * 70)
print("FUTURESIGNAL FEATURE ENGINEERING COMPLETED")
print("=" * 70)