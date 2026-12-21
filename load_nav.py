import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "data" / "bluestock_mf.db"
engine = create_engine(f"sqlite:///{DB_PATH}")

file_path = BASE_DIR / "data" / "processed" / "clean_nav.csv"
df = pd.read_csv(file_path)

# Load NAV data into fact_nav
df.to_sql(
    name="fact_nav",
    con=engine,
    if_exists="append",
    index=False
)

print("NAV data loaded successfully!")
print("Rows loaded:", len(df))

engine.dispose()