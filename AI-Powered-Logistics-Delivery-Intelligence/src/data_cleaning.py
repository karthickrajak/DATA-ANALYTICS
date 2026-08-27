import pandas as pd

# Load dataset
df = pd.read_csv("data/logistics_data.csv")

# Convert date
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# -----------------------------
# FEATURE ENGINEERING
# -----------------------------

# 1. Delay in minutes
df["Delay_Minutes"] = (
    df["Actual_Time_Min"] - df["Estimated_Time_Min"]
)

# 2. Delay flag
df["Delay_Flag"] = (
    df["Delivery_Status"] == "Delayed"
).astype(int)

# 3. Order month
df["Order_Month"] = df["Order_Date"].dt.month

# 4. Order month name
df["Order_Month_Name"] = df["Order_Date"].dt.month_name()

# 5. Day of week
df["Day_of_Week"] = df["Order_Date"].dt.day_name()

# 6. Day number
df["Day_Number"] = df["Order_Date"].dt.day

# 7. Week number
df["Week_Number"] = df["Order_Date"].dt.isocalendar().week

# 8. Weekend flag
df["Is_Weekend"] = (
    df["Order_Date"].dt.dayofweek >= 5
).astype(int)

# 9. Route efficiency
df["Route_Efficiency"] = (
    df["Estimated_Time_Min"] /
    df["Actual_Time_Min"]
).round(3)

# 10. Delay percentage
df["Delay_Percentage"] = (
    df["Delay_Minutes"] /
    df["Estimated_Time_Min"] * 100
).round(2)

# -----------------------------
# DISPLAY RESULTS
# -----------------------------

print("\nNew Dataset Shape:")
print(df.shape)

print("\nNew Columns:")
print(df.columns.tolist())

print("\nSample Feature Engineered Data:")
print(
    df[
        [
            "Delivery_ID",
            "Estimated_Time_Min",
            "Actual_Time_Min",
            "Delay_Minutes",
            "Delay_Flag",
            "Order_Month_Name",
            "Day_of_Week",
            "Is_Weekend",
            "Route_Efficiency",
            "Delay_Percentage"
        ]
    ].head(10)
)

print("\nAverage Delay:")
print(df["Delay_Minutes"].mean())

print("\nDelayed Deliveries:")
print(df["Delay_Flag"].sum())

print("\nAverage Route Efficiency:")
print(df["Route_Efficiency"].mean())