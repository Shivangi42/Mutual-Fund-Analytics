# Data Dictionary – Mutual Fund Analytics

## 1. dim_fund

**Purpose:** Stores master information about mutual fund schemes.

**Source:** `fund_master.csv` (original file: `1788499983024-b042c300-01_fund_master.csv`)

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | TEXT | Unique AMFI code identifying a mutual fund scheme. |
| fund_house | TEXT | Name of the mutual fund company. |
| scheme_name | TEXT | Name of the mutual fund scheme. |
| category | TEXT | Broad category of the mutual fund. |
| sub_category | TEXT | Specific subcategory of the fund. |
| plan | TEXT | Type of plan, such as Direct or Regular. |
| launch_date | DATE | Date the scheme was launched. |
| benchmark | TEXT | Index used to compare fund performance. |
| expense_ratio_pct | REAL | Annual fund management expenses as a percentage. |
| exit_load_pct | REAL | Fee charged when an investor exits the fund. |
| fund_manager | TEXT | Name of the fund manager. |
| risk_category | TEXT | Risk classification of the scheme. |
| sebi_category_code | TEXT | SEBI classification code for the scheme. |
| min_sip_amount | REAL | Minimum amount required to start a SIP. |
| min_lumpsum_amount | REAL | Minimum amount required for a lump-sum investment. |

## 2. dim_date

**Purpose:** Stores calendar information for analysing data by date.

**Source:** Date values derived from `clean_nav.csv`; other fields are calculated using Python.

| Column | Data Type | Business Definition |
|---|---|---|
| date | TEXT | Unique calendar date in YYYY-MM-DD format. |
| year | INTEGER | Calendar year extracted from the date. |
| month | INTEGER | Month number (1–12). |
| quarter | INTEGER | Calendar quarter (1–4). |
| is_weekday | INTEGER | Indicates whether the date is a weekday (1) or weekend (0). |

## 3. fact_nav

**Purpose:** Stores historical Net Asset Value (NAV) data for mutual fund schemes.

**Source:** `clean_nav.csv`

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | TEXT | AMFI code identifying the mutual fund scheme. |
| date | TEXT | Date of the NAV observation. |
| nav | REAL | Net Asset Value of the scheme on that date. |
| daily_return_pct | REAL | Daily percentage change in NAV, if calculated. |

## 4. fact_transactions

**Purpose:** Stores investor transactions such as SIP, lump-sum investments and redemptions.

**Source:** `clean_transactions.csv`

| Column | Data Type | Business Definition |
|---|---|---|
| tx_id | INTEGER | Automatically generated unique transaction ID. |
| investor_id | TEXT | Unique identifier of the investor. |
| transaction_date | TEXT | Date when the transaction occurred. |
| amfi_code | TEXT | AMFI code of the mutual fund scheme. |
| transaction_type | TEXT | Type of transaction: SIP, Lumpsum or Redemption. |
| amount_inr | REAL | Transaction amount in Indian Rupees. |
| state | TEXT | State where the investor is located. |
| city | TEXT | Investor's city. |
| city_tier | TEXT | Classification of the investor's city by tier. |
| age_group | TEXT | Age group of the investor. |
| gender | TEXT | Gender category recorded in the dataset. |
| annual_income_lakh | REAL | Investor's annual income in lakh rupees. |
| payment_mode | TEXT | Method used to make the transaction. |
| kyc_status | TEXT | Investor's Know Your Customer verification status. |

## 5. fact_performance

**Purpose:** Stores mutual fund performance and risk-related metrics.

**Source:** `clean_performance.csv`

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | TEXT | Unique AMFI code of the scheme. |
| scheme_name | TEXT | Name of the mutual fund scheme. |
| fund_house | TEXT | Name of the mutual fund company. |
| category | TEXT | Category of the mutual fund. |
| plan | TEXT | Direct or Regular plan. |
| return_1yr_pct | REAL | Fund return over one year in percentage. |
| return_3yr_pct | REAL | Fund return over three years in percentage. |
| return_5yr_pct | REAL | Fund return over five years in percentage. |
| benchmark_3yr_pct | REAL | Benchmark return over three years in percentage. |
| alpha | REAL | Measure of fund performance relative to its expected return. |
| beta | REAL | Measure of fund sensitivity to market movements. |
| sharpe_ratio | REAL | Risk-adjusted return measured using total volatility. |
| sortino_ratio | REAL | Risk-adjusted return measured using downside risk. |
| std_dev_ann_pct | REAL | Annualised standard deviation of returns. |
| max_drawdown_pct | REAL | Largest percentage decline from a peak to a trough. |
| aum_crore | REAL | Assets Under Management in crore rupees. |
| expense_ratio_pct | REAL | Annual expense ratio in percentage. |
| morningstar_rating | INTEGER | Morningstar rating assigned to the scheme. |
| risk_grade | TEXT | Risk grade assigned to the scheme. |
| invalid_return_flag | INTEGER | 1 if any return value is invalid; otherwise 0. |
| negative_sharpe_flag | INTEGER | 1 if the Sharpe ratio is negative; otherwise 0. |
| expense_ratio_flag | INTEGER | 1 if expense ratio is outside the specified range; otherwise 0. |

## 6. fact_aum

**Purpose:** Stores Assets Under Management information for each fund house over time.

**Source:** `1788499984134-b0cbf625-03_aum_by_fund_house.csv`

| Column | Data Type | Business Definition |
|---|---|---|
| fund_house | TEXT | Name of the mutual fund company. |
| date | TEXT | Date of the AUM record. |
| aum_lakh_crore | REAL | Assets Under Management in lakh crore rupees. |
| num_schemes | INTEGER | Number of mutual fund schemes managed by the fund house. |

## Database Relationships

- `dim_fund.amfi_code` is referenced by `fact_nav`, `fact_transactions` and `fact_performance`.
- `dim_date.date` is referenced by `fact_nav`, `fact_transactions` and `fact_aum`.
- `dim_fund` contains master scheme information.
- `dim_date` contains calendar information.
- Fact tables store NAV, transaction, performance and AUM data.

## Notes

- TEXT: Stores text values.
- INTEGER: Stores whole numbers.
- REAL: Stores numeric values, including decimal numbers.
- DATE: Represents a date in the database schema.
- The date columns in this SQLite database are stored as TEXT in YYYY-MM-DD format.
- Flag columns use 1 for True and 0 for False.
- `tx_id` is automatically generated by SQLite.
