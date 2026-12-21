import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "data" / "bluestock_mf.db"
engine = create_engine(f"sqlite:///{DB_PATH}")

file_path = BASE_DIR / "data" / "processed" / "clean_performance.csv"
df = pd.read_csv(file_path)

df.to_sql(
    name="fact_performance",
    con=engine,
    if_exists="append",
    index=False
)

print("Performance data loaded successfully!")
print("Rows loaded:", len(df))

engine.dispose()