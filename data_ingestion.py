
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# The exact 10 original BlueStock datasets
original_files = [
    "01_fund_master.csv",
    "02_nav_history.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]

# Store datasets
datasets = {}

# Store report information
report = []


# ==========================================
# 2. HELPER FUNCTION
# ==========================================

def find_column(df, candidates):

    # Normalize column names for comparison
    normalized_columns = {
        str(col).lower().replace("_", "").replace(" ", ""): col
        for col in df.columns
    }

    for candidate in candidates:

        key = candidate.lower().replace("_", "").replace(" ", "")

        if key in normalized_columns:
            return normalized_columns[key]

    return None


def normalize_codes(series):

    codes = series.dropna().astype(str).str.strip()

    # Remove .0 added when codes were read as numbers
    codes = codes.str.replace(r"\.0$", "", regex=True)

    return set(codes[codes != ""])


# ==========================================
# 3. LOAD ALL 10 CSV DATASETS
# ==========================================

print("\n" + "=" * 60)
print("TASK 3: DATA INGESTION")
print("=" * 60)

for filename in original_files:

    file_path = RAW_DIR / filename

    if not file_path.exists():

        print(f"\nMISSING FILE: {filename}")
        report.append(f"MISSING DATASET: {filename}")
        continue

    try:

        df = pd.read_csv(file_path)

        datasets[filename] = df

        print("\n" + "-" * 60)
        print("Dataset:", filename)

        # Shape
        print("\nShape:")
        print(df.shape)

        # Data types
        print("\nData Types:")
        print(df.dtypes)

        # First five rows
        print("\nFirst Five Rows:")
        print(df.head())

        # Missing values
        missing = df.isnull().sum()

        print("\nMissing Values:")
        print(missing)

        # Duplicate records
        duplicates = df.duplicated().sum()

        print("\nDuplicate Rows:")
        print(duplicates)

        # Save dataset inspection results
        report.append(f"\nDATASET: {filename}")
        report.append(f"Rows: {df.shape[0]}")
        report.append(f"Columns: {df.shape[1]}")
        report.append(f"Duplicate rows: {duplicates}")

        report.append("\nColumn data types:")
        report.append(df.dtypes.to_string())

        report.append("\nMissing values:")
        report.append(missing.to_string())

        if missing.sum() > 0:
            report.append("OBSERVATION: Missing values found.")

        if duplicates > 0:
            report.append("OBSERVATION: Duplicate records found.")

    except Exception as e:

        print(f"Error loading {filename}: {e}")
        report.append(f"ERROR loading {filename}: {e}")


print("\nOriginal datasets loaded:", len(datasets))
print("Expected original datasets:", len(original_files))


# ==========================================
# 4. EXPLORE FUND MASTER
# ==========================================

print("\n" + "=" * 60)
print("TASK 6: FUND MASTER EXPLORATION")
print("=" * 60)

fund_master = datasets.get("01_fund_master.csv")

if fund_master is not None:

    print("\nFund Master Shape:")
    print(fund_master.shape)

    print("\nColumn Names:")
    print(fund_master.columns.tolist())

    # Identify relevant columns
    fund_house_col = find_column(
        fund_master,
        ["fund_house", "fundhouse", "amc_name"]
    )

    category_col = find_column(
        fund_master,
        ["category", "fund_category"]
    )

    subcategory_col = find_column(
        fund_master,
        ["sub_category", "subcategory", "fund_sub_category"]
    )

    risk_col = find_column(
        fund_master,
        ["risk_category", "risk_grade", "risk_level", "risk"]
    )

    code_col = find_column(
        fund_master,
        ["amfi_code", "scheme_code", "schemeCode", "amfi_scheme_code"]
    )

    # Explore fund houses
    if fund_house_col:

        print("\nUnique Fund Houses:")
        print(fund_master[fund_house_col].dropna().unique())

        print("\nFund House Counts:")
        print(fund_master[fund_house_col].value_counts())

        report.append("\nUNIQUE FUND HOUSES")
        report.append(str(fund_master[fund_house_col].nunique()))

        report.append(fund_master[fund_house_col].value_counts().to_string())

    else:
        print("\nFund house column not identified.")

    # Explore categories
    if category_col:

        print("\nUnique Categories:")
        print(fund_master[category_col].dropna().unique())

        print("\nCategory Counts:")
        print(fund_master[category_col].value_counts())

        report.append("\nCATEGORY COUNTS")
        report.append(fund_master[category_col].value_counts().to_string())

    else:
        print("\nCategory column not identified.")

    # Explore sub-categories
    if subcategory_col:

        print("\nUnique Sub-Categories:")
        print(fund_master[subcategory_col].dropna().unique())

        print("\nSub-Category Counts:")
        print(fund_master[subcategory_col].value_counts())

        report.append("\nSUB-CATEGORY COUNTS")
        report.append(fund_master[subcategory_col].value_counts().to_string())

    else:
        print("\nSub-category column not identified.")

    # Explore risk grades
    if risk_col:

        print("\nUnique Risk Grades:")
        print(fund_master[risk_col].dropna().unique())

        print("\nRisk Grade Counts:")
        print(fund_master[risk_col].value_counts())

        report.append("\nRISK GRADE COUNTS")
        report.append(fund_master[risk_col].value_counts().to_string())

    else:
        print("\nRisk grade column not identified.")

    # Explore AMFI scheme codes
    if code_col:

        codes = normalize_codes(fund_master[code_col])

        print("\nAMFI Scheme Code Column:", code_col)
        print("Total Unique Scheme Codes:", len(codes))

        print("\nSample AMFI Codes:")
        print(list(codes)[:10])

        print("\nDuplicate Scheme Codes:")
        print(fund_master[code_col].duplicated().sum())

        report.append("\nAMFI SCHEME CODE EXPLORATION")
        report.append(f"Code column: {code_col}")
        report.append(f"Unique scheme codes: {len(codes)}")

        # Examine identifier lengths
        code_lengths = pd.Series(
            [len(code) for code in codes]
        )

        print("\nScheme Code Length Distribution:")
        print(code_lengths.value_counts().sort_index())

        report.append(
            "\nScheme code length distribution:"
        )
        report.append(
            code_lengths.value_counts().sort_index().to_string()
        )

    else:
        print("\nAMFI scheme code column not identified.")

else:

    print("Fund master dataset could not be loaded.")


# ==========================================
# 5. VALIDATE AMFI SCHEME CODES
# ==========================================

print("\n" + "=" * 60)
print("TASK 7: AMFI CODE VALIDATION")
print("=" * 60)

nav_history = datasets.get("02_nav_history.csv")

if fund_master is not None and nav_history is not None:

    fund_code_col = find_column(
        fund_master,
        ["amfi_code", "scheme_code", "schemeCode", "amfi_scheme_code"]
    )

    nav_code_col = find_column(
        nav_history,
        ["amfi_code", "scheme_code", "schemeCode", "amfi_scheme_code"]
    )

    if fund_code_col and nav_code_col:

        fund_codes = normalize_codes(
            fund_master[fund_code_col]
        )

        nav_codes = normalize_codes(
            nav_history[nav_code_col]
        )

        matched_codes = fund_codes.intersection(nav_codes)

        missing_codes = fund_codes - nav_codes

        print("\nTotal Unique Fund Master Codes:", len(fund_codes))

        print("Total Unique NAV History Codes:", len(nav_codes))

        print("Matched Codes:", len(matched_codes))

        print("Missing Codes:", len(missing_codes))

        print("\nMissing AMFI Codes:")
        print(sorted(missing_codes))

        report.append("\nAMFI CODE VALIDATION")
        report.append(f"Fund master codes: {len(fund_codes)}")
        report.append(f"NAV history codes: {len(nav_codes)}")
        report.append(f"Matched codes: {len(matched_codes)}")
        report.append(f"Missing codes: {len(missing_codes)}")
        report.append(f"Missing code list: {sorted(missing_codes)}")

        if len(missing_codes) == 0:
            print("\nValidation Successful!")
            report.append("Validation successful.")

        else:
            print("\nValidation requires attention.")
            report.append("Some scheme codes are missing from NAV history.")

    else:

        print("\nCould not identify the AMFI code columns.")
        print("Fund master columns:", fund_master.columns.tolist())
        print("NAV history columns:", nav_history.columns.tolist())

        report.append("\nAMFI VALIDATION NOT COMPLETED.")
        report.append("Check actual scheme code column names.")

else:

    print("\nFund master or NAV history is unavailable.")
    report.append("\nAMFI VALIDATION NOT COMPLETED.")


# ==========================================
# 6. SAVE DATA QUALITY REPORT
# ==========================================

report_path = REPORT_DIR / "data_quality_summary.txt"

with open(report_path, "w", encoding="utf-8") as file:

    file.write("BLUESTOCK MUTUAL FUND ANALYTICS\n")
    file.write("DAY 1 DATA QUALITY SUMMARY\n")
    file.write("=" * 60 + "\n")

    file.write("\n".join(report))

print("\n" + "=" * 60)
print("DATA INGESTION AND VALIDATION COMPLETED")
print("=" * 60)

print("Loaded datasets:", len(datasets))
print("Report saved at:", report_path)
