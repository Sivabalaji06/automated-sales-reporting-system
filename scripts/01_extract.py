import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
RAW_FILE = DATA_DIR / "raw_sales_sample.csv"

def main():
    print("Reading raw sales CSV...")
    df = pd.read_csv(RAW_FILE, parse_dates=["date"])
    print(f"Loaded {len(df)} rows")

    # Write staging file
    staging = DATA_DIR / "sales_staging.csv"
    df.to_csv(staging, index=False)
    print(f"Staging file written: {staging}")

if __name__ == "__main__":
    main()

