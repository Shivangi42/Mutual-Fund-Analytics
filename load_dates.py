import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

# 1. Project directory
BASE_DIR = Path(__file__).resolve().parent

# 2. Connect to database
DB_PATH = BASE_DIR / "data" / "bluestock_mf.db"
engine = create_engine(f"sqlite:///{DB_PATH}")

# 3. Read cleaned NAV data
file_path = BASE_DIR / "data" / "processed" / "clean_nav.csv"
df = pd.read_csv(file_path)

# 4. Extract unique dates
dates = pd.to_datetime(df["date"], errors="coerce").dropna().drop_duplicates()

# 5. Create date dimension
date_df = pd.DataFrame({
    "date": dates.dt.strftime("%Y-%m-%d").values,
    "year": dates.dt.year.values,
    "month": dates.dt.month.values,
    "quarter": dates.dt.quarter.values,
    "is_weekday": (dates.dt.dayofweek < 5).astype(int).values
})

# 6. Load into SQLite
date_df.to_sql(
    name="dim_date",
    con=engine,
    if_exists="append",
    index=False
)

print("Date dimension loaded successfully!")
print("Rows loaded:", len(date_df))

engine.dispose()