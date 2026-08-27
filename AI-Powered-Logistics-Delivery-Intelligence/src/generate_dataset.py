import pandas as pd
import numpy as np

# Reproducible results
np.random.seed(42)

# Number of deliveries
n = 10000

# Generate delivery IDs
delivery_ids = [f"D{10001 + i}" for i in range(n)]

# Dates
dates = pd.date_range(
    start="2025-01-01",
    end="2025-12-31",
    periods=n
)

# Locations
warehouses = [
    "Chennai Central",
    "Chennai North",
    "Chennai South",
    "Chennai West"
]

locations = [
    "Anna Nagar",
    "T Nagar",
    "Velachery",
    "Tambaram",
    "Adyar",
    "Porur",
    "Guindy",
    "OMR",
    "Perungudi",
    "Sholinganallur"
]

traffic_levels = ["Low", "Medium", "High"]
weather_conditions = ["Clear", "Cloudy", "Rain"]
vehicle_types = ["Bike", "Van", "Truck"]
priorities = ["Low", "Medium", "High"]

# Generate basic data
df = pd.DataFrame({
    "Delivery_ID": delivery_ids,
    "Order_Date": dates,
    "Warehouse": np.random.choice(warehouses, n),
    "Customer_Location": np.random.choice(locations, n),
    "Distance_KM": np.round(np.random.uniform(2, 50, n), 2),
    "Traffic_Level": np.random.choice(
        traffic_levels,
        n,
        p=[0.35, 0.40, 0.25]
    ),
    "Weather": np.random.choice(
        weather_conditions,
        n,
        p=[0.60, 0.25, 0.15]
    ),
    "Vehicle_Type": np.random.choice(
        vehicle_types,
        n,
        p=[0.55, 0.30, 0.15]
    ),
    "Driver_ID": np.random.choice(
        [f"DR{100 + i}" for i in range(50)],
        n
    ),
    "Delivery_Priority": np.random.choice(
        priorities,
        n,
        p=[0.25, 0.50, 0.25]
    )
})

# Estimated delivery time
df["Estimated_Time_Min"] = (
    15
    + df["Distance_KM"] * 2
    + np.random.normal(0, 5, n)
).round().astype(int)

# Traffic impact
traffic_delay = df["Traffic_Level"].map({
    "Low": 0,
    "Medium": 8,
    "High": 20
})

# Weather impact
weather_delay = df["Weather"].map({
    "Clear": 0,
    "Cloudy": 3,
    "Rain": 15
})

# Vehicle impact
vehicle_delay = df["Vehicle_Type"].map({
    "Bike": 0,
    "Van": 5,
    "Truck": 10
})

# Generate actual delivery time
random_delay = np.random.normal(5, 8, n)

df["Actual_Time_Min"] = (
    df["Estimated_Time_Min"]
    + traffic_delay
    + weather_delay
    + vehicle_delay
    + random_delay
).round().astype(int)

# Prevent unrealistic values
df["Actual_Time_Min"] = df["Actual_Time_Min"].clip(lower=10)

# Fuel cost
fuel_rate = df["Vehicle_Type"].map({
    "Bike": 2.5,
    "Van": 5.5,
    "Truck": 8.0
})

df["Fuel_Cost"] = (
    df["Distance_KM"] * fuel_rate
).round(2)

# Delivery status
df["Delivery_Status"] = np.where(
    df["Actual_Time_Min"] > df["Estimated_Time_Min"] + 10,
    "Delayed",
    "On Time"
)

# Save dataset
df.to_csv(
    "data/logistics_data.csv",
    index=False
)

print("Dataset created successfully!")
print(f"Total records: {len(df)}")
print(f"Total columns: {len(df.columns)}")

print("\nFirst 5 records:")
print(df.head())

print("\nDelivery Status:")
print(df["Delivery_Status"].value_counts())