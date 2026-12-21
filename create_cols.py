import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

folders = [
    BASE_DIR / "data" / "raw",
    BASE_DIR / "data" / "processed"
]

for folder in folders:
    print("\nFOLDER:", folder.name)

    for file in folder.glob("*.csv"):
        df = pd.read_csv(file, nrows=5)

        print("\nFILE:", file.name)
        print("COLUMNS:", list(df.columns))
        print("TOTAL:", len(df.columns))