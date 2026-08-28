import pandas as pd

df = pd.read_csv("data/customer_feedback.csv")

print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- COLUMNS ---")
print(df.columns.tolist())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE ROWS ---")
print(df.duplicated().sum())

print("\n--- RATING DISTRIBUTION ---")
print(df["rating"].value_counts().sort_index())

print("\n--- PRODUCT DISTRIBUTION ---")
print(df["product"].value_counts())

print("\n--- CHANNEL DISTRIBUTION ---")
print(df["channel"].value_counts())

print("\n--- CUSTOMER SEGMENTS ---")
print(df["customer_segment"].value_counts())