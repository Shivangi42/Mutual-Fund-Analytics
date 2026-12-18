
import requests
import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"

RAW_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================
# 2. MUTUAL FUND SCHEME DETAILS
# ==========================================

schemes = {
    "HDFC_Top_100_Direct": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

# ==========================================
# 3. FUNCTION TO FETCH NAV DATA
# ==========================================

def fetch_nav(scheme_name, scheme_code):

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:
        print(f"\nFetching {scheme_name}...")

        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()

        # Validate API response
        if "data" not in data or not data["data"]:
            print(f"No NAV data found for {scheme_name}")
            return False

        # Convert JSON records into DataFrame
        df = pd.DataFrame(data["data"])

        # Add scheme information
        df["scheme_code"] = scheme_code
        df["scheme_name"] = scheme_name

        # Save NAV history
        output_file = RAW_DIR / f"{scheme_name}_NAV.csv"

        df.to_csv(output_file, index=False)

        print("Successfully fetched!")
        print("Scheme:", scheme_name)
        print("Records:", len(df))
        print("Saved:", output_file.name)
        print(df.head())

        return True

    except requests.exceptions.RequestException as e:
        print(f"API request failed for {scheme_name}: {e}")

    except (ValueError, KeyError) as e:
        print(f"Invalid API response for {scheme_name}: {e}")

    except Exception as e:
        print(f"Unexpected error for {scheme_name}: {e}")

    return False


# ==========================================
# 4. FETCH ALL SIX SCHEMES
# ==========================================

if __name__ == "__main__":

    successful = 0
    failed = 0

    for name, code in schemes.items():

        result = fetch_nav(name, code)

        if result:
            successful += 1
        else:
            failed += 1

    print("\n" + "=" * 50)
    print("NAV FETCHING SUMMARY")
    print("=" * 50)

    print("Total schemes:", len(schemes))
    print("Successful:", successful)
    print("Failed:", failed)

    print("\nNAV fetching process completed!")
