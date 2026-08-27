import pandas as pd

DATA_PATH = "data/raw/hospital_daily_data.csv"

df = pd.read_csv(DATA_PATH)

print("=" * 70)
print("FUTURESIGNAL AI - DATA INSPECTION")
print("=" * 70)

print("\n1. DATASET SHAPE")
print("-" * 70)
print(f"Rows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")

print("\n2. COLUMN NAMES")
print("-" * 70)

for column in df.columns:
    print(column)

print("\n3. DATA TYPES")
print("-" * 70)
print(df.dtypes)

print("\n4. MISSING VALUES")
print("-" * 70)

missing = df.isnull().sum()

print(
    missing[missing > 0]
    if missing.sum() > 0
    else "No missing values found."
)

print("\n5. DUPLICATE ROWS")
print("-" * 70)
print(f"Duplicates: {df.duplicated().sum()}")

print("\n6. RISK DISTRIBUTION")
print("-" * 70)
print(df["future_risk_level"].value_counts())

print("\n7. NUMERICAL SUMMARY")
print("-" * 70)

print(
    df[
        [
            "emergency_admissions",
            "occupied_beds",
            "bed_occupancy_rate",
            "occupied_icu_beds",
            "icu_occupancy_rate",
            "nurse_workload",
            "doctor_workload",
            "ventilator_utilization",
            "medicine_consumption",
            "future_risk_score",
        ]
    ].describe().round(2)
)

print("\n8. HIGHEST RISK DAYS")
print("-" * 70)

high_risk = (
    df[
        [
            "date",
            "bed_occupancy_rate",
            "icu_occupancy_rate",
            "nurse_workload",
            "ventilator_utilization",
            "future_risk_score",
            "future_risk_level",
        ]
    ]
    .sort_values(
        "future_risk_score",
        ascending=False
    )
    .head(10)
)

print(high_risk.to_string(index=False))

print("\n" + "=" * 70)
print("DATA INSPECTION COMPLETED")
print("=" * 70)