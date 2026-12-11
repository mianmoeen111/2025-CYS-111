# Lab 10 (AI) - Airbnb Data Cleaning
# Dataset: NYC_Airbnb.csv
# Keep this Python file in the same folder as NYC_Airbnb.csv.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the dataset
file_name = "NYC_Airbnb.csv"
df = pd.read_csv(file_name)

# Remember original number of rows
original_rows = len(df)

# 2. Inspect the dataset
print("First 5 rows:")
print(df.head())
print("\nDataset shape:", df.shape)
print("\nColumn names:", df.columns.tolist())
print("\nDataset information:")
df.info()
print("\nStatistical summary:")
print(df.describe())
print("\nMissing values:")
print(df.isnull().sum())
print("\nMissing values percentage:")
print((df.isnull().sum() / len(df)) * 100)

# 3. Visualize missing values
plt.figure(figsize=(12, 5))
sns.heatmap(df.isnull(), cbar=False)
plt.title("Missing Values in NYC Airbnb Dataset")
plt.tight_layout()
plt.show()

# 4. Fill missing text values
df["name"] = df["name"].fillna("Unknown")
df["host_name"] = df["host_name"].fillna("Unknown")

# 5. Fill missing reviews_per_month
no_reviews = df["number_of_reviews"] == 0
df.loc[no_reviews, "reviews_per_month"] = (
    df.loc[no_reviews, "reviews_per_month"].fillna(0)
)
median_reviews = df["reviews_per_month"].median()
df["reviews_per_month"] = df["reviews_per_month"].fillna(median_reviews)

# 6. Check and remove duplicate records
print("\nDuplicate rows:", df.duplicated().sum())
print("Duplicate listing IDs:", df["id"].duplicated().sum())
df = df.drop_duplicates()
df = df.drop_duplicates(subset="id", keep="first")

# 7. Convert last_review into date format
df["last_review"] = pd.to_datetime(df["last_review"], errors="coerce")
print("\nData types after date conversion:")
print(df.dtypes)

# 8. Check invalid values
print("\nNegative prices:", (df["price"] < 0).sum())
print("Zero prices:", (df["price"] == 0).sum())
print("Invalid minimum nights:", (df["minimum_nights"] <= 0).sum())
print("Negative reviews:", (df["number_of_reviews"] < 0).sum())
print(
    "Invalid availability:",
    ((df["availability_365"] < 0) | (df["availability_365"] > 365)).sum()
)

# 9. Remove invalid values
df = df[
    (df["price"] > 0) &
    (df["minimum_nights"] > 0) &
    (df["number_of_reviews"] >= 0) &
    (df["availability_365"].between(0, 365))
].copy()

# 10. Visualize price outliers
plt.figure(figsize=(10, 4))
sns.boxplot(x=df["price"], color="skyblue")
plt.title("Price Outliers Before Removal")
plt.tight_layout()
plt.show()

# 11. Calculate IQR and remove price outliers
Q1 = df["price"].quantile(0.25)
Q3 = df["price"].quantile(0.75)
IQR = Q3 - Q1
lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["price"] < lower_limit) |
    (df["price"] > upper_limit)
]
print("\nQ1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower limit:", lower_limit)
print("Upper limit:", upper_limit)
print("Number of price outliers:", len(outliers))

df = df[
    (df["price"] >= lower_limit) &
    (df["price"] <= upper_limit)
].copy()

# 12. Standardize room_type text
df["room_type"] = df["room_type"].str.strip().str.lower()

# 13. Display final cleaned dataset
print("\nFirst 10 cleaned rows:")
print(df.head(10).to_string(index=False))
print("\nFinal shape:", df.shape)
print("Rows removed:", original_rows - len(df))
print("\nMissing values after cleaning:")
print(df.isnull().sum())
print("\nRoom types:", df["room_type"].unique())

# 14. Save cleaned dataset
df.to_csv("NYC_Airbnb_Cleaned.csv", index=False)
print("\nSaved successfully as NYC_Airbnb_Cleaned.csv")
