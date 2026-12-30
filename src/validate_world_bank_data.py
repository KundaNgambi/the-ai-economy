
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. DEFINE DATA DIRECTORY
# --------------------------------------------------

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"


# --------------------------------------------------
# 2. DEFINE DATASETS
# --------------------------------------------------

datasets = {
    "manufacturing_value_added": "manufacturing_value_added.csv",
    "services_value_added": "services_value_added.csv",
    "industry_value_added": "industry_value_added.csv",
    "gdp_growth": "gdp_growth.csv",
    "productivity": "Productivity.csv"
}


# --------------------------------------------------
# 3. LOAD DATASETS
# --------------------------------------------------

loaded_datasets = {}

for name, filename in datasets.items():

    df = pd.read_csv(RAW_DIR / filename)

    loaded_datasets[name] = df

    print(f"Loaded: {name}")
    print(f"Records: {len(df)}")


# --------------------------------------------------
# 4. INSPECT PRODUCTIVITY DATA
# --------------------------------------------------

productivity_df = loaded_datasets["productivity"]

print("\nPRODUCTIVITY DATASET")
print(productivity_df.head())

print("\nMISSING VALUES")
print(productivity_df.isnull().sum())

print("\nAVAILABLE YEARS")
print(sorted(productivity_df["year"].unique()))


# --------------------------------------------------
# 5. SORT PRODUCTIVITY DATA
# --------------------------------------------------

productivity_df = productivity_df.sort_values(
    by=["economy_id", "year"],
    ascending=[True, True]
).copy()


# --------------------------------------------------
# 6. CALCULATE PREVIOUS PRODUCTIVITY
# --------------------------------------------------

productivity_df["previous_productivity"] = (
    productivity_df.groupby("economy_id")["Productivity"]
    .shift(1)
)


# --------------------------------------------------
# 7. CALCULATE PRODUCTIVITY GROWTH
# --------------------------------------------------

productivity_df["productivity_growth"] = (
    (
        productivity_df["Productivity"]
        - productivity_df["previous_productivity"]
    )
    / productivity_df["previous_productivity"]
) * 100


# --------------------------------------------------
# 8. STORE PREPARED DATASET
# --------------------------------------------------

loaded_datasets["productivity_prepared"] = productivity_df


# --------------------------------------------------
# 9. REVIEW CALCULATIONS
# --------------------------------------------------

print("\nPRODUCTIVITY GROWTH CALCULATIONS")

print(
    productivity_df[
        [
            "economy_id",
            "year",
            "Productivity",
            "previous_productivity",
            "productivity_growth"
        ]
    ].head(15)
)


# --------------------------------------------------
# 10. CHECK DUPLICATES
# --------------------------------------------------

print("\nDUPLICATE ECONOMY-YEAR RECORDS")

print(
    productivity_df.duplicated(
        subset=["economy_id", "year"]
    ).sum()
)
