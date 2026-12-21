import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

# 1. Project folder
BASE_DIR = Path(__file__).resolve().parent

# 2. Database connection
DB_PATH = BASE_DIR / "data" / "bluestock_mf.db"
engine = create_engine(f"sqlite:///{DB_PATH}")

# 3. Read fund master CSV
raw_dir = BASE_DIR / "data" / "raw"

file_path = list(raw_dir.glob("*fund_master*.csv"))[0]
df = pd.read_csv(file_path)

# 4. Load data into dim_fund table
df.to_sql(
    name="dim_fund",
    con=engine,
    if_exists="append",
    index=False
)

print("Fund master data loaded successfully!")
print("Rows loaded:", len(df))