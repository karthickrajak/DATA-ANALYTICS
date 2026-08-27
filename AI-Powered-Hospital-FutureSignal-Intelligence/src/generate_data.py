import pandas as pd
import numpy as np

# ============================================================
# AI-POWERED HOSPITAL FUTURESIGNAL INTELLIGENCE
# Synthetic Hospital Data Generator
# ============================================================

np.random.seed(42)

# ------------------------------------------------------------
# 1. DATE RANGE
# ------------------------------------------------------------

dates = pd.date_range(
    start="2024-01-01",
    end="2026-08-24",
    freq="D"
)

df = pd.DataFrame({"date": dates})

n = len(df)

# ------------------------------------------------------------
# 2. CALENDAR FEATURES
# ------------------------------------------------------------

df["day_of_week"] = df["date"].dt.day_name()
df["day_number"] = df["date"].dt.dayofweek
df["month"] = df["date"].dt.month
df["quarter"] = df["date"].dt.quarter
df["year"] = df["date"].dt.year

# Weekend indicator
df["is_weekend"] = (
    df["day_number"] >= 5
).astype(int)

# ------------------------------------------------------------
# 3. SEASONAL FACTORS
# ------------------------------------------------------------

# Mild seasonal variation
seasonal_factor = (
    1
    + 0.08 * np.sin(
        2 * np.pi * df["date"].dt.dayofyear / 365
    )
)

# Weekly emergency pattern
weekly_factor = np.where(
    df["is_weekend"] == 1,
    1.12,
    1.0
)

# ------------------------------------------------------------
# 4. EMERGENCY ADMISSIONS
# ------------------------------------------------------------

base_emergency = (
    85
    * seasonal_factor
    * weekly_factor
)

df["emergency_admissions"] = np.random.poisson(
    np.maximum(base_emergency, 1)
)

# ------------------------------------------------------------
# 5. OUTPATIENT VISITS
# ------------------------------------------------------------

outpatient_base = (
    420
    * seasonal_factor
)

# Lower outpatient activity on weekends
outpatient_base = np.where(
    df["is_weekend"] == 1,
    outpatient_base * 0.55,
    outpatient_base
)

df["outpatient_visits"] = np.random.poisson(
    np.maximum(outpatient_base, 1)
)

# ------------------------------------------------------------
# 6. SURGERIES
# ------------------------------------------------------------

surgery_base = np.where(
    df["is_weekend"] == 1,
    18,
    34
)

df["surgeries"] = np.random.poisson(
    surgery_base
)

# ------------------------------------------------------------
# 7. TOTAL HOSPITAL BEDS
# ------------------------------------------------------------

df["total_beds"] = 500

# ------------------------------------------------------------
# 8. AVERAGE LENGTH OF STAY
# ------------------------------------------------------------

df["average_length_of_stay"] = np.round(
    np.random.normal(
        loc=4.8,
        scale=0.7,
        size=n
    ).clip(2, 10),
    2
)

# ------------------------------------------------------------
# 9. OCCUPIED BEDS
# ------------------------------------------------------------

bed_demand = (
    230
    + df["emergency_admissions"] * 1.65
    + df["surgeries"] * 1.8
    + df["average_length_of_stay"] * 12
    + np.random.normal(0, 15, n)
)

df["occupied_beds"] = np.round(
    bed_demand
).clip(
    180,
    df["total_beds"]
).astype(int)

# ------------------------------------------------------------
# 10. BED OCCUPANCY RATE
# ------------------------------------------------------------

df["bed_occupancy_rate"] = np.round(
    df["occupied_beds"]
    / df["total_beds"]
    * 100,
    2
)

# ------------------------------------------------------------
# 11. ICU CAPACITY
# ------------------------------------------------------------

df["icu_beds"] = 80

icu_demand = (
    18
    + df["emergency_admissions"] * 0.38
    + df["average_length_of_stay"] * 1.5
    + np.random.normal(0, 3, n)
)

df["occupied_icu_beds"] = np.round(
    icu_demand
).clip(
    15,
    df["icu_beds"]
).astype(int)

# ------------------------------------------------------------
# 12. ICU OCCUPANCY
# ------------------------------------------------------------

df["icu_occupancy_rate"] = np.round(
    df["occupied_icu_beds"]
    / df["icu_beds"]
    * 100,
    2
)

# ------------------------------------------------------------
# 13. DOCTORS
# ------------------------------------------------------------

df["doctors_available"] = np.random.randint(
    38,
    52,
    n
)

# ------------------------------------------------------------
# 14. NURSES
# ------------------------------------------------------------

df["nurses_available"] = np.random.randint(
    115,
    151,
    n
)

# ------------------------------------------------------------
# 15. STAFF ABSENCE
# ------------------------------------------------------------

df["staff_absence"] = np.random.randint(
    3,
    18,
    n
)

# ------------------------------------------------------------
# 16. NURSE WORKLOAD
# ------------------------------------------------------------

df["nurse_workload"] = np.round(
    df["occupied_beds"]
    / df["nurses_available"],
    2
)

# ------------------------------------------------------------
# 17. DOCTOR WORKLOAD
# ------------------------------------------------------------

df["doctor_workload"] = np.round(
    (
        df["emergency_admissions"]
        + df["outpatient_visits"] * 0.25
    )
    / df["doctors_available"],
    2
)

# ------------------------------------------------------------
# 18. VENTILATORS
# ------------------------------------------------------------

df["ventilators"] = 60

ventilator_demand = (
    12
    + df["occupied_icu_beds"] * 0.42
    + np.random.normal(0, 3, n)
)

df["ventilators_in_use"] = np.round(
    ventilator_demand
).clip(
    5,
    df["ventilators"]
).astype(int)

# ------------------------------------------------------------
# 19. VENTILATOR UTILIZATION
# ------------------------------------------------------------

df["ventilator_utilization"] = np.round(
    df["ventilators_in_use"]
    / df["ventilators"]
    * 100,
    2
)

# ------------------------------------------------------------
# 20. WAITING TIME
# ------------------------------------------------------------

df["average_wait_time"] = np.round(
    (
        25
        + df["emergency_admissions"] * 0.12
        + df["bed_occupancy_rate"] * 0.18
        + np.random.normal(0, 5, n)
    ).clip(10, 150),
    2
)

# ------------------------------------------------------------
# 21. MEDICINE CONSUMPTION
# ------------------------------------------------------------

df["medicine_consumption"] = np.round(
    (
        650
        + df["emergency_admissions"] * 4
        + df["outpatient_visits"] * 0.35
        + np.random.normal(0, 60, n)
    ).clip(400, 2500)
).astype(int)

# ------------------------------------------------------------
# 22. MEDICINE STOCK
# ------------------------------------------------------------

df["medicine_opening_stock"] = np.random.randint(
    3000,
    6000,
    n
)

df["medicine_closing_stock"] = (
    df["medicine_opening_stock"]
    - df["medicine_consumption"]
).clip(
    100,
    6000
)

# ------------------------------------------------------------
# 23. READMISSION RATE
# ------------------------------------------------------------

df["readmission_rate"] = np.round(
    np.random.normal(
        8,
        1.5,
        n
    ).clip(3, 15),
    2
)

# ------------------------------------------------------------
# 24. DISCHARGE COUNT
# ------------------------------------------------------------

df["discharges"] = np.round(
    (
        df["occupied_beds"] * 0.18
        + np.random.normal(0, 5, n)
    ).clip(10, 150)
).astype(int)

# ------------------------------------------------------------
# 25. EMERGING RISK SIGNALS
# ------------------------------------------------------------

# ICU pressure
icu_pressure = (
    df["icu_occupancy_rate"] > 82
)

# Bed pressure
bed_pressure = (
    df["bed_occupancy_rate"] > 85
)

# Staff pressure
staff_pressure = (
    df["nurse_workload"] > 4.0
)

# Emergency pressure
emergency_pressure = (
    df["emergency_admissions"]
    > df["emergency_admissions"].rolling(14).mean()
    * 1.15
)

# Medicine pressure
medicine_pressure = (
    df["medicine_closing_stock"] < 1200
)

# ------------------------------------------------------------
# 26. FUTURE RISK SCORE
# ------------------------------------------------------------

risk_score = (
    icu_pressure.astype(int) * 30
    + bed_pressure.astype(int) * 25
    + staff_pressure.astype(int) * 20
    + emergency_pressure.astype(int) * 15
    + medicine_pressure.astype(int) * 10
)

df["future_risk_score"] = (
    risk_score.clip(0, 100)
)

# ------------------------------------------------------------
# 27. FUTURE RISK LEVEL
# ------------------------------------------------------------

df["future_risk_level"] = pd.cut(
    df["future_risk_score"],
    bins=[
        -1,
        25,
        50,
        75,
        100
    ],
    labels=[
        "Low",
        "Moderate",
        "High",
        "Critical"
    ]
)

# ------------------------------------------------------------
# 28. CRITICAL SIGNAL COUNT
# ------------------------------------------------------------

df["critical_signal_count"] = (
    icu_pressure.astype(int)
    + bed_pressure.astype(int)
    + staff_pressure.astype(int)
    + emergency_pressure.astype(int)
    + medicine_pressure.astype(int)
)

# ------------------------------------------------------------
# 29. DATA QUALITY
# ------------------------------------------------------------

df = df.sort_values("date")

# Remove temporary calendar helper
# Keep useful calendar features for analytics.

# ------------------------------------------------------------
# 30. SAVE DATASET
# ------------------------------------------------------------

output_path = (
    "data/raw/hospital_daily_data.csv"
)

df.to_csv(
    output_path,
    index=False
)

# ------------------------------------------------------------
# 31. SUMMARY
# ------------------------------------------------------------

print("=" * 60)
print("FUTURESIGNAL AI - HOSPITAL DATA GENERATOR")
print("=" * 60)

print(f"Dataset created successfully!")
print(f"Rows    : {len(df)}")
print(f"Columns : {len(df.columns)}")
print(f"File    : {output_path}")

print("\nDate range:")
print(df["date"].min(), "to", df["date"].max())

print("\nRisk distribution:")
print(
    df["future_risk_level"]
    .value_counts()
    .sort_index()
)

print("\nDataset preview:")
print(
    df[
        [
            "date",
            "emergency_admissions",
            "occupied_beds",
            "bed_occupancy_rate",
            "occupied_icu_beds",
            "icu_occupancy_rate",
            "nurse_workload",
            "future_risk_score",
            "future_risk_level"
        ]
    ].head(10)
)

print("\nFutureSignal data generation completed!")
print("=" * 60)