import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

def generate_report():
    df = pd.read_csv(DATA_DIR / "sales_cleaned.csv", parse_dates=["date"])

    daily = df.groupby(df["date"].dt.date).agg(
        total_revenue=("revenue","sum"),
        total_profit=("profit","sum")
    ).reset_index()

    out_file = DATA_DIR / "sales_report.xlsx"

    with pd.ExcelWriter(out_file, engine="xlsxwriter") as writer:
        daily.to_excel(writer, sheet_name="daily_summary", index=False)

    print(f"Excel report generated: {out_file}")

if __name__ == "__main__":
    generate_report()

