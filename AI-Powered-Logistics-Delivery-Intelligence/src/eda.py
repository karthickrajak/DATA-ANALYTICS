import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/logistics_data.csv")

# Convert date
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Feature engineering
df["Delay_Minutes"] = (
    df["Actual_Time_Min"] - df["Estimated_Time_Min"]
)

df["Delay_Flag"] = (
    df["Delivery_Status"] == "Delayed"
).astype(int)

df["Route_Efficiency"] = (
    df["Estimated_Time_Min"] /
    df["Actual_Time_Min"]
)

# --------------------------------
# 1. DELIVERY STATUS
# --------------------------------

status_counts = df["Delivery_Status"].value_counts()

print("\nDelivery Status:")
print(status_counts)

plt.figure(figsize=(7, 5))
status_counts.plot(kind="bar")
plt.title("Delivery Status Distribution")
plt.xlabel("Delivery Status")
plt.ylabel("Number of Deliveries")
plt.tight_layout()
plt.show()


# --------------------------------
# 2. TRAFFIC VS DELAY
# --------------------------------

traffic_delay = (
    df.groupby("Traffic_Level")["Delay_Flag"]
    .mean()
    .sort_values(ascending=False)
)

print("\nDelay Rate by Traffic Level:")
print((traffic_delay * 100).round(2))

plt.figure(figsize=(7, 5))
(traffic_delay * 100).plot(kind="bar")
plt.title("Delay Rate by Traffic Level")
plt.xlabel("Traffic Level")
plt.ylabel("Delay Rate (%)")
plt.tight_layout()
plt.show()


# --------------------------------
# 3. WEATHER VS DELAY
# --------------------------------

weather_delay = (
    df.groupby("Weather")["Delay_Flag"]
    .mean()
    .sort_values(ascending=False)
)

print("\nDelay Rate by Weather:")
print((weather_delay * 100).round(2))


# --------------------------------
# 4. VEHICLE VS DELAY
# --------------------------------

vehicle_delay = (
    df.groupby("Vehicle_Type")["Delay_Flag"]
    .mean()
    .sort_values(ascending=False)
)

print("\nDelay Rate by Vehicle:")
print((vehicle_delay * 100).round(2))


# --------------------------------
# 5. WAREHOUSE VS DELAY
# --------------------------------

warehouse_delay = (
    df.groupby("Warehouse")["Delay_Flag"]
    .mean()
    .sort_values(ascending=False)
)

print("\nDelay Rate by Warehouse:")
print((warehouse_delay * 100).round(2))


# --------------------------------
# 6. LOCATION VS DELAY
# --------------------------------

location_delay = (
    df.groupby("Customer_Location")["Delay_Flag"]
    .mean()
    .sort_values(ascending=False)
)

print("\nDelay Rate by Customer Location:")
print((location_delay * 100).round(2))


# --------------------------------
# 7. DISTANCE VS ACTUAL TIME
# --------------------------------

print("\nCorrelation between Distance and Actual Time:")

correlation = df[
    ["Distance_KM", "Actual_Time_Min"]
].corr()

print(correlation)


# --------------------------------
# 8. PRIORITY VS DELAY
# --------------------------------

priority_delay = (
    df.groupby("Delivery_Priority")["Delay_Flag"]
    .mean()
    .sort_values(ascending=False)
)

print("\nDelay Rate by Priority:")
print((priority_delay * 100).round(2))