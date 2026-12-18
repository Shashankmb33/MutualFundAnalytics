import pandas as pd
from pathlib import Path

# Find the project folder
BASE_DIR = Path(__file__).resolve().parent

# Find the raw data folder
RAW_DIR = BASE_DIR / "data" / "raw"

# Get all CSV files
csv_files = sorted(RAW_DIR.glob("*.csv"))

print("BLUESTOCK MUTUAL FUND DATA INGESTION")
print("=" * 50)

print("Total CSV files:", len(csv_files))

# Read each CSV file
for file in csv_files:

    print("\nDataset:", file.name)

    df = pd.read_csv(file)

    print("\nShape:")
    print(df.shape)

    print("\nColumn data types:")
    print(df.dtypes)

    print("\nFirst five rows:")
    print(df.head())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:")
    print(df.duplicated().sum())

print("\nDATA INGESTION COMPLETED!")