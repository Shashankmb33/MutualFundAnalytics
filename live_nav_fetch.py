
import requests
import pandas as pd
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Raw data folder
RAW_DIR = BASE_DIR / "data" / "raw"

# Mutual fund scheme codes
schemes = {
    "HDFC Top 100": "125497",
    "SBI Bluechip": "119551",
    "ICICI Bluechip": "120503",
    "Nippon Large Cap": "118632",
    "Axis Bluechip": "119092",
    "Kotak Bluechip": "120841"
}

all_nav_data = []

for scheme_name, scheme_code in schemes.items():

    print("\nFetching:", scheme_name)

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        nav_data = pd.DataFrame(data["data"])

        nav_data["scheme_name"] = scheme_name
        nav_data["scheme_code"] = scheme_code

        all_nav_data.append(nav_data)

        print("Successfully fetched", len(nav_data), "records")

    except Exception as error:
        print("Error:", error)

if all_nav_data:

    final_data = pd.concat(all_nav_data, ignore_index=True)

    output_file = RAW_DIR / "live_nav_data.csv"

    final_data.to_csv(output_file, index=False)

    print("\nLive NAV data saved successfully!")
    print("Total records:", len(final_data))
    print("Saved at:", output_file)

else:
    print("\nNo NAV data was fetched.")
