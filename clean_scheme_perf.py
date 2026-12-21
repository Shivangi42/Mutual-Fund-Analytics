import pandas as pd 
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

raw_dir = BASE_DIR / "data" / "raw"

input_file = list(raw_dir.glob("*scheme_perform*.csv"))[0]

df = pd.read_csv(input_file)

#validate numeric values
return_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct"
]

for col in return_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

#flag invalid return values
df["invalid_return_flag"] = df[return_cols].isna().any(axis=1)

#flag negative sharp values
df["sharpe_ratio"]=pd.to_numeric(df["sharpe_ratio"],errors="coerce")

df["negative_sharpe_flag"]=df["sharpe_ratio"]<0

#check expense ratio
df["expense_ratio_pct"] = pd.to_numeric(
    df["expense_ratio_pct"], errors="coerce")
df["expense_ratio_flag"] = ~df["expense_ratio_pct"].between(0.1, 2.5)

# 4. Display anomalies
print("Invalid return records:")
print(df[df["invalid_return_flag"]])

print("Negative Sharpe ratios:")
print(df[df["negative_sharpe_flag"]])

print("Expense ratio anomalies:")
print(df[df["expense_ratio_flag"]])

# 5. Save cleaned data
output_file = (
    BASE_DIR / "data" / "processed" / "clean_performance.csv"
)

df.to_csv(output_file, index=False)

print("Scheme performance data cleaned successfully!")
print("Final shape:", df.shape)


