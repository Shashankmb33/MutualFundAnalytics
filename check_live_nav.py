
import pandas as pd
from pathlib import Path

# Find project folder
BASE_DIR = Path(__file__).resolve().parent

# Find downloaded NAV file
file_path = BASE_DIR / "data" / "raw" / "live_nav_data.csv"

# Read the CSV file
df = pd.read_csv(file_path)

print("LIVE NAV DATA CHECK")
print("=" * 40)

print("\nTotal rows and columns:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nFirst five records:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nSchemes downloaded:")
print(df["scheme_name"].value_counts())

print("\nDATA CHECK COMPLETED")
