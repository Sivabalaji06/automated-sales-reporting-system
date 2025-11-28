import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

def main():
    staging = DATA_DIR / "sales_staging.csv"
    products = DATA_DIR / "product_info.csv"
    stores = DATA_DIR / "store_details.csv"

    df = pd.read_csv(staging, parse_dates=["date"])
    prod = pd.read_csv(products)
    stores_df = pd.read_csv(stores)

    df = df.merge(prod, on="product_id", how="left")
    df = df.merge(stores_df, on="store_id", how="left")

    df["quantity"] = df["quantity"].fillna(0).astype(int)
    df["unit_price"] = df["unit_price"].fillna(0).astype(float)
    df["discount"] = df["discount"].fillna(0).astype(float)

    df["revenue"] = df["quantity"] * df["unit_price"] - df["discount"]
    df["cost"] = df["quantity"] * df["cost_price"]
    df["profit"] = df["revenue"] - df["cost"]

    cleaned = df[[
        "sale_id","date","product_id","store_id","quantity","unit_price","discount",
        "revenue","cost","profit","region","product_name","category"
    ]]

    out = DATA_DIR / "sales_cleaned.csv"
    cleaned.to_csv(out, index=False, date_format="%Y-%m-%d")
    print(f"Cleaned data written: {out}")

if __name__ == "__main__":
    main()

