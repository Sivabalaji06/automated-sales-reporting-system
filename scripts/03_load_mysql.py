import os
import pandas as pd
import mysql.connector
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
CLEANED_FILE = DATA_DIR / "sales_cleaned.csv"

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME"),
}

def connect():
    return mysql.connector.connect(**DB_CONFIG)

def main():
    df = pd.read_csv(CLEANED_FILE, parse_dates=["date"])
    conn = connect()
    cursor = conn.cursor()

    insert_sql = """
    INSERT INTO sales_cleaned
    (sale_id, date, product_id, store_id, quantity, unit_price, discount, revenue, cost, profit, region, product_name, category)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    ON DUPLICATE KEY UPDATE
      quantity=VALUES(quantity),
      unit_price=VALUES(unit_price),
      discount=VALUES(discount),
      revenue=VALUES(revenue),
      cost=VALUES(cost),
      profit=VALUES(profit)
    """

    for _, row in df.iterrows():
        vals = (
            int(row["sale_id"]), row["date"],
            int(row["product_id"]), int(row["store_id"]),
            int(row["quantity"]), float(row["unit_price"]), float(row["discount"]),
            float(row["revenue"]), float(row["cost"]), float(row["profit"]),
            row["region"], row["product_name"], row["category"]
        )
        cursor.execute(insert_sql, vals)

    conn.commit()
    cursor.close()
    conn.close()

    print("Loaded cleaned data into MySQL")

if __name__ == "__main__":
    main()

