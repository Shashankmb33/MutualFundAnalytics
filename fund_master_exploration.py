
import pandas as pd
from pathlib import Path

# Find the project folder
BASE_DIR = Path(__file__).resolve().parent

# Load Fund Master dataset
file_path = BASE_DIR / "data" / "raw" / "01_fund_master.csv"

df = pd.read_csv(file_path)

print("FUND MASTER EXPLORATION")
print("=" * 50)

# 1. Total records
print("\nTotal records:", len(df))

# 2. Unique fund houses
print("\nUNIQUE FUND HOUSES:")
print(df["fund_house"].unique())

# 3. Unique categories
print("\nUNIQUE CATEGORIES:")
print(df["category"].unique())

# 4. Unique sub-categories
print("\nUNIQUE SUB-CATEGORIES:")
print(df["sub_category"].unique())

# 5. Unique risk categories
print("\nUNIQUE RISK CATEGORIES:")
print(df["risk_category"].unique())

# 6. AMFI scheme codes
print("\nAMFI SCHEME CODES:")
print(df["amfi_code"].head(10))

print("\nFUND MASTER EXPLORATION COMPLETED!")
