

import requests
import pandas as pd
from pathlib import Path

# Project directories
RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

# World Bank indicators
indicators = {
    "manufacturing_value_added": "NV.IND.MANF.ZS",
    "services_value_added": "NV.SRV.TOTL.ZS",
    "industry_value_added": "NV.IND.TOTL.ZS",
    "gdp_growth": "NY.GDP.MKTP.KD.ZG",
    "Productivity": "SL.GDP.PCAP.EM.KD"
}

BASE_URL = "https://api.worldbank.org/v2/country/all/indicator/"

for name, indicator_code in indicators.items():

    url = (
        f"{BASE_URL}{indicator_code}"
        "?format=json&date=2020:2025&per_page=20000"
    )

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    result = response.json()

    if name == "Productivity":
        print("\nPRODUCTIVITY API URL:")
        print(url)

        print("\nAPI RESPONSE METADATA:")
        print(result[0])

        print("\nFIRST AND LAST OBSERVATION YEARS:")
        print(result[1][0]["date"])
        print(result[1][-1]["date"])

    if len(result) < 2 or result[1] is None:
        print(f"No data returned for {name}")
        continue

    df = pd.DataFrame(result[1])
    # print(df.columns.tolist())

    # Extract the economy identifier
    df["economy_id"] = df["country"].apply(
        lambda item: item["id"] if isinstance(item, dict) else None
    )

    # Extract the economy name
    df["country"] = df["country"].apply(
        lambda item: item["value"] if isinstance(item, dict) else item
    )

    # Select and rename the required columns
    df = df[
        ["countryiso3code", "economy_id", "country", "date", "value"]
    ]

    df.columns = [
        "country_code",
        "economy_id",
        "country",
        "year",
        name
    ]
    # print(df.head())
    df.to_csv(
        RAW_DIR / f"{name}.csv",
        index=False
    )

    print(f"Downloaded: {name}")
    print(f"Records: {len(df)}")
