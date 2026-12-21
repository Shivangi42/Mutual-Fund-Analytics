import pandas as pd 
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

raw_dir = BASE_DIR / "data" / "raw"

input_file = list(raw_dir.glob("*investor_trans*.csv"))[0]

df = pd.read_csv(input_file)

df["transaction_type"]=df['transaction_type'].str.strip().str.lower()

df["transaction_type"] = df["transaction_type"].replace({
    "sip": "SIP",
    "lumpsum": "Lumpsum",
    "lump sum": "Lumpsum",
    "redemption": "Redemption"
})

# Check unexpected transaction types
print("Transaction types:", df["transaction_type"].unique())

#validate amount_inr
df["amount_inr"]=pd.to_numeric(df["amount_inr"],errors="coerce")
df=df[df["amount_inr"]>0]

#convert date
df["transaction_date"]=pd.to_datetime(df['transaction_date'],errors="coerce")


# Remove records with invalid dates
df = df.dropna(subset=["transaction_date"])

# 4. Standardise and check KYC status
df["kyc_status"] = df["kyc_status"].str.strip().str.title()
print(df["kyc_status"].value_counts(dropna=False))


# 5. Save cleaned data
output_file = (
    BASE_DIR / "data" / "processed" / "clean_transactions.csv"
)

df.to_csv(output_file, index=False)

print("Investor transaction data cleaned successfully!")
print("Final shape:", df.shape)
