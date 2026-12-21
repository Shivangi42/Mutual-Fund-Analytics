
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# Find NAV file
raw_dir = BASE_DIR / "data" / "raw"
input_file = list(raw_dir.glob("*nav_histo*.csv"))[0]

df = pd.read_csv(input_file)

df["date"] = pd.to_datetime(df["date"], errors="coerce")

# sort data
df = df.sort_values(by=["amfi_code", "date"])

# remove duplicates
df = df.drop_duplicates(subset=["amfi_code", "date"])

# fill nav within each fund
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# validate
df = df[df["nav"] > 0]

# save cleaned data
output_file = BASE_DIR / "data" / "processed" / "clean_nav.csv"
df.to_csv(output_file, index=False)

print("NAV data cleaned and saved successfully!")
