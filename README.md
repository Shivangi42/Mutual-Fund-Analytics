# Mutual Fund Analytics Capstone Project

## Project Overview
This project focuses on exploring and analyzing mutual fund datasets using Python and Pandas. It includes data ingestion, data quality checking, fund master data exploration, AMFI code validation, and fetching historical Net Asset Value (NAV) data using the MFAPI.

## Objectives
- Load and explore 10 provided mutual fund CSV datasets.
- Understand dataset structure, columns, data types, and missing values.
- Identify duplicate records and perform basic data quality checks.
- Explore fund houses, categories, subcategories, and risk grades.
- Validate mutual fund scheme codes between fund master and NAV datasets.
- Fetch historical NAV data for selected mutual fund schemes using MFAPI.
- Save data quality results for documentation.

## Technologies Used
- Python
- Pandas
- Requests
- Pathlib
- MFAPI

## Project Structure

```text
Mutual_Fund_Analytics/
│
├── data/
│   └── raw/
│       ├── 01_fund_master.csv
│       ├── 02_nav_history.csv
│       ├── 03_aum_by_fund_house.csv
│       ├── 04_monthly_sip_inflows.csv
│       ├── 05_category_inflows.csv
│       ├── 06_industry_folio_count.csv
│       ├── 07_scheme_performance.csv
│       ├── 08_investor_transactions.csv
│       ├── 09_portfolio_holdings.csv
│       └── 10_benchmark_indices.csv
│
├── reports/
│   └── data_quality_summary.txt
│
├── data_ingestion.py
├── live_nav_fetch.py
├── requirements.txt
└── README.md
```

## Installation

Install the required Python libraries:

```bash
pip install -r requirements.txt
```

## How to Run

### 1. Data Ingestion and Quality Analysis

```bash
python data_ingestion.py
```

This script loads the provided CSV datasets, displays their structure, checks missing values and duplicates, explores fund master data, validates scheme codes, and generates a data quality report.

### 2. Historical NAV Data Fetching

```bash
python live_nav_fetch.py
```

This script fetches historical NAV data for six selected mutual fund schemes through the MFAPI and saves the results as CSV files inside `data/raw/`.

## Output
- Dataset exploration results in the terminal.
- Data quality report saved as `reports/data_quality_summary.txt`.
- Historical NAV CSV files for successfully fetched schemes.

## Data Source
- Provided mutual fund CSV datasets.
- MFAPI: https://www.mfapi.in/

## Note
The NAV fetching script requires an internet connection. The downloaded NAV files depend on