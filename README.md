Automated Sales Reporting System (End-to-End BI Project)
An end-to-end Business Intelligence (BI) pipeline that ingests raw sales data, cleans and transforms it, loads into MySQL, and automatically generates Excel sales reports. This project simulates how companies automate reporting using Python, SQL, databases, and cloud automations.
🚀 Tech Stack
Python (pandas, XlsxWriter)
MySQL
SQL
Excel Automation
Apps Script (Google Sheets → MySQL sync)
GitHub Actions (Daily automation)
Zapier (Email/Slack report delivery)
Zoho Analytics (Dashboarding)
�� Project Structure
automated-sales-reporting-system/
│
├── data/
│   ├── raw_sales_sample.csv
│   ├── product_info.csv
│   ├── store_details.csv
│   ├── sales_staging.csv
│   ├── sales_cleaned.csv
│   └── sales_report.xlsx
│
├── scripts/
│   ├── 01_extract.py
│   ├── 02_transform.py
│   ├── 03_load_mysql.py
│   └── 04_generate_excel_report.py
│
├── mysql/
│   ├── schema.sql
│   └── sample_queries.sql
│
├── google_sheets/
│   └── apps_script_code.gs
│
├── .github/workflows/
│   └── pipeline.yml
│
├── requirements.txt
└── README.md
🔄 Pipeline Workflow
Extract
Reads raw sales data from CSV/API and saves a staging file.
Transform
Cleans data, merges product & store info, calculates revenue, cost, and profit.
Load
Loads cleaned data into a MySQL database using ON DUPLICATE KEY UPDATE.
Report
Automatically generates an Excel report with daily revenue and profit charts.
Automate
GitHub Actions runs this pipeline every day at 2 AM and produces an Excel file.
Deliver
Zapier sends the Excel report to email/Slack.
Visualize
Data can be imported into Zoho Analytics for dashboards.
🛠️ Setup Instructions
1. Clone the repository
git clone https://github.com/Sivabalaji06/automated-sales-reporting-system.git
cd automated-sales-reporting-system
2. Install dependencies
pip install -r requirements.txt
3. Configure MySQL
Run:
mysql -u root -p < mysql/schema.sql
4. Add environment variables
Create a .env file:
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=sales_reporting
5. Run pipeline locally
python scripts/01_extract.py
python scripts/02_transform.py
python scripts/03_load_mysql.py
python scripts/04_generate_excel_report.py
📊 Generated Excel Report
Includes:
Daily revenue summary
Daily profit summary
Line chart automatically created using XlsxWriter
🤖 Automation (GitHub Actions)
The file .github/workflows/pipeline.yml automates:
Extraction
Transformation
Loading
Excel report generation
Uploading artifacts
Runs daily at 02:00 UTC.
📈 Zoho Analytics Dashboard
You can upload sales_cleaned.csv or connect MySQL directly to build:
Revenue trend chart
Region-wise revenue chart
Top 10 products chart
📩 Zapier Integration
Zap workflow performs:
Trigger: File created in GitHub Actions / Google Drive
Action: Email / Slack message with Excel attachment
⭐ Project Highlights
Complete real-world ETL + Reporting project
Uses Python, SQL, MySQL, Excel, Zapier, Zoho Analytics
Fully automated using GitHub Actions
Perfect for resumes, portfolios, and BI/Data Engineer roles
📬 Author
Sivabalaji A
