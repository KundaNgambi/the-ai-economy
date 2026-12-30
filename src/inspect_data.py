

import pandas as pd
from pathlib import Path

# Locate the raw data directory
RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"

# Load manufacturing data
df = pd.read_csv(RAW_DIR / "manufacturing_value_added.csv")

# 1. Display the first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# # 2. Display the dataset dimensions
print("\nDATASET DIMENSIONS")
print(df.shape)

# # 3. Display column information
print("\nDATASET INFORMATION")
print(df.info())

# # 4. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# # 5. Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

#investigating missing country codes

print("\nCOUNTRIES WITH MISSING COUNTRY CODES")
print(df[df["country_code"].isnull()].head(10))

print("\nCOUNTRY NAMES")
print(df["country"].unique()[:20])

print("\nOBSERVATIONS PER YEAR")
print(df["year"].value_counts().sort_index())