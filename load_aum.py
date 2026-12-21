import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "data" / "bluestock_mf.db"
engine = create_engine(f"sqlite:///{DB_PATH}")

file_path = BASE_DIR / "data" / "raw" / "1788499984134-b0cbf625-03_aum_by_fund_house.csv"
df = pd.read_csv(file_path)

# Keep only columns present in fact_aum
df = df[[
    "fund_house",
    "date",
    "aum_lakh_crore",
    "num_schemes"
]]

df.to_sql(
    name="fact_aum",
    con=engine,
    if_exists="append",
    index=False
)

print("AUM data loaded successfully!")
print("Rows loaded:", len(df))

engine.dispose()