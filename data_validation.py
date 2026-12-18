
import pandas as pd
from pathlib import Path

# Find project folder
BASE_DIR = Path(__file__).resolve().parent

# Find raw data folder
RAW_DIR = BASE_DIR / "data" / "raw"

# Load two datasets
fund_master = pd.read_csv(RAW_DIR / "01_fund_master.csv")
nav_history = pd.read_csv(RAW_DIR / "02_nav_history.csv")

# Get unique AMFI codes
fund_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

# Compare the codes
missing_codes = fund_codes - nav_codes

print("AMFI CODE VALIDATION")
print("=" * 40)

print("Total fund master codes:", len(fund_codes))
print("Total NAV history codes:", len(nav_codes))

print("Codes missing from NAV history:", len(missing_codes))

if missing_codes:
    print("Missing AMFI codes:", missing_codes)
else:
    print("SUCCESS: All fund master codes exist in NAV history.")

print("\nDATA QUALITY CHECK COMPLETED")
