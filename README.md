# Sales Analytics Dashboard

A reusable end-to-end sales analytics template built with Python, Pandas, SQL/SQLite, and Power BI.
Drop in any sales CSV that matches the required column schema and the entire pipeline — cleaning,
database load, SQL reports, and Power BI dashboard — refreshes automatically.

---

## Dashboard Preview

![Sales Analytics Dashboard](dashboard/01_full_dashboard_overview.png)

---

## Business Problem

A retail company sells products across three categories — Technology, Furniture, and Office Supplies — to customers in four segments across the United States. Leadership needs answers to the following questions:

- Which products and categories are actually profitable, not just high-revenue?
- Is the business growing year-over-year, and which quarters drive that growth?
- Which customer segments and geographies represent the highest opportunity?
- What is a fair average order value, and which segment exceeds it most consistently?

This project builds the data pipeline and dashboard that answers each of those questions from raw order data.

---

## Tech Stack

| Layer | Tool | Purpose |
|---|---|---|
| Data Generation | Python, NumPy | Simulate 500 realistic sales orders |
| Data Cleaning | Python, Pandas | Standardise types, engineer features, remove errors |
| Data Storage | SQLite (`sqlite3`) | Store cleaned data in a queryable relational database |
| SQL Analysis | SQLite SQL | Answer 17 business questions with documented queries |
| Visualisation | Power BI Desktop | Interactive dashboard with slicers, KPI cards, and charts |
| Notebook | Jupyter | Step-by-step cleaning walkthrough for review |

---

## Dataset

**Source:** Synthetically generated (reproducible with `scripts/generate_data.py`, seed = 42)  
**Volume:** 500 orders, 2023–2024, 30 US cities across 19 states  
**Raw file:** `data/raw/sales_data_raw.csv` (12 columns)  
**Cleaned file:** `data/processed/sales_data_clean.csv` (17 columns)

| Column | Type | Description |
|---|---|---|
| Order ID | Text | Unique order identifier (ORD-00001 …) |
| Order Date | Date | Order placement date (YYYY-MM-DD) |
| Customer ID | Text | Anonymised customer reference |
| Customer Segment | Text | Consumer / Corporate / Home Office / Small Business |
| Product | Text | Product name (20 unique products) |
| Category | Text | Technology / Furniture / Office Supplies |
| City | Text | US delivery city |
| State | Text | US delivery state |
| Quantity | Integer | Units ordered |
| Revenue | Decimal | Total sale value (unit price × quantity) |
| Cost | Decimal | Total cost (unit cost × quantity) |
| Profit | Decimal | Revenue minus Cost |
| Year* | Integer | Extracted from Order Date |
| Month* | Integer | Extracted from Order Date (1–12) |
| Month-Year* | Text | e.g. "2024-03" — for time-series charts |
| Quarter* | Text | Q1 / Q2 / Q3 / Q4 |
| Profit Margin %* | Decimal | (Profit / Revenue) × 100 |

*Added during Phase 2 data cleaning

---

## Project Workflow

```
Phase 1  →  Phase 2  →  Phase 3  →  Phase 4
Generate     Clean &      SQL in       Power BI
raw CSV      engineer     SQLite       Dashboard
             features
```

| Phase | Description | Key Output |
|---|---|---|
| 1 | Generate a realistic 500-row sales dataset | `data/raw/sales_data_raw.csv` |
| 2 | Clean data, fix types, add 5 derived columns | `data/processed/sales_data_clean.csv` |
| 3 | Load into SQLite, write and run 17 SQL queries | `reports/*.csv`, `database/sales_analytics.db` |
| 4 | Build interactive Power BI dashboard | `dashboard/Sales_Analytics_Dashboard.pbix` |

---

## Key Dashboard KPIs

| Metric | Value | DAX Measure |
|---|---|---|
| Total Revenue | $256,332 | `SUM(Sales[Revenue])` |
| Total Profit | $50,202 | `SUM(Sales[Profit])` |
| Total Orders | 500 | `COUNTROWS(Sales)` |
| Avg Order Value | $512.66 | `DIVIDE([Total Revenue],[Total Orders],0)` |
| Avg Profit Margin | 20.96% | `DIVIDE([Total Profit],[Total Revenue],0)*100` |
| YoY Revenue Growth | +7.4% | (2023: $123,603 → 2024: $132,729) |

---

## SQL Business Questions Answered

All queries are in `sql/sales_analysis_queries.sql`. Results are exported to `reports/`.

| Report File | Business Question |
|---|---|
| `kpi_summary.csv` | What are the overall revenue, profit, and order KPIs? |
| `monthly_revenue.csv` | How do revenue and profit trend across 24 months? |
| `category_performance.csv` | Which category drives the most revenue vs. highest margin? |
| `top_products.csv` | What are the top 5 products by revenue and profitability? |
| `city_performance.csv` | Which 5 cities generate the highest sales? |
| `state_performance.csv` | How is revenue distributed across all 19 states? |
| `segment_analysis.csv` | Which customer segment has the highest average order value? |
| `quarterly_performance.csv` | Which quarter performs best, and is it improving YoY? |
| `year_over_year.csv` | Did the business grow from 2023 to 2024? |
| `profit_margin_by_category.csv` | Which category is most profitable per dollar of revenue? |

---

## Key Business Insights

**1. Technology leads revenue but Office Supplies leads profitability.**
Technology accounts for 52% of revenue ($133,157) but carries only a 16.45% profit margin. Office Supplies earns $5,837 in revenue (2.3% of total) with a 24.47% margin — the highest of any category. Scaling Office Supplies is a low-risk path to improving blended profitability.

**2. Revenue grew 7.4% year-over-year, with momentum accelerating into Q4 2024.**
Total revenue rose from $123,603 in 2023 to $132,729 in 2024. Q4 2024 generated $40,395 — the second-best quarter in the dataset — suggesting a strengthening seasonal trend heading into 2025.

**3. Corporate customers have a 61% higher average order value than Small Business.**
Corporate averages $612.90 per order vs. $380.23 for Small Business. Acquiring one Corporate account is revenue-equivalent to 1.6 Small Business accounts, making this segment the highest-leverage growth target.

**4. California and Texas together account for nearly 45% of total revenue.**
California ($59,235) and Texas ($54,541) contribute $113,776 combined. However, Massachusetts (23.85% margin) and Washington (23.19%) deliver the best profitability per dollar of revenue, despite smaller volumes — they merit targeted investment.

**5. The Laptop drives 20% of revenue but is the lowest-margin product in the top 5.**
The Laptop generates $52,078 in revenue with a 15.54% margin. The Standing Desk ($34,099, 21.98% margin) and Couch ($32,418, 21.35% margin) earn significantly more per dollar sold. A product-mix shift toward high-margin Furniture alongside Technology would improve overall profitability.

---

## Folder Structure

```
Sales Analytics Dashboard/
├── data/
│   ├── raw/
│   │   └── sales_data_raw.csv          # Original 500-row dataset (12 columns)
│   └── processed/
│       └── sales_data_clean.csv        # Cleaned dataset (17 columns)
├── database/
│   └── sales_analytics.db              # SQLite database — table: sales
├── notebooks/
│   └── sales_data_cleaning.ipynb       # Interactive cleaning walkthrough
├── scripts/
│   ├── generate_data.py                # Phase 1: generate raw dataset
│   ├── clean_sales_data.py             # Phase 2: clean and engineer features
│   ├── load_to_sqlite.py               # Phase 3: load CSV into SQLite
│   └── run_sql_analysis.py             # Phase 3: run queries, export CSVs
├── sql/
│   └── sales_analysis_queries.sql      # 17 documented SQL queries
├── reports/
│   ├── kpi_summary.csv
│   ├── monthly_revenue.csv
│   ├── category_performance.csv
│   ├── top_products.csv
│   ├── city_performance.csv
│   ├── state_performance.csv
│   ├── segment_analysis.csv
│   ├── quarterly_performance.csv
│   ├── year_over_year.csv
│   └── profit_margin_by_category.csv
├── dashboard/
│   ├── Sales_Analytics_Dashboard.pbix  # Power BI dashboard file
│   ├── dax_measures.txt                # DAX formulas reference
│   └── 01_full_dashboard_overview.png  # Dashboard screenshot
├── .gitignore
├── requirements.txt
└── README.md
```

---

## How to Run

**Requirements:** Python 3.8+, pip

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/sales-analytics-dashboard.git
cd sales-analytics-dashboard

# 2. Install dependencies
pip install -r requirements.txt

# 3. Generate the raw dataset
python scripts/generate_data.py

# 4. Clean the data and engineer features
python scripts/clean_sales_data.py

# 5. Load into SQLite database
python scripts/load_to_sqlite.py

# 6. Run SQL analysis and export reports
python scripts/run_sql_analysis.py

# 7. Open the Power BI dashboard
#    Open Power BI Desktop → File → Open → dashboard/Sales_Analytics_Dashboard.pbix
```

> **Note:** Steps 3–6 are fully automated Python scripts. The Power BI file (step 7) requires Power BI Desktop installed on Windows (free download from Microsoft).

---

## How to Use Your Own Sales Data

This project is a reusable template. You can replace the sample dataset with any real or new
sales CSV and the full pipeline will regenerate — cleaned data, SQLite database, SQL reports,
and the Power BI dashboard — in under a minute.

### Step 1 — Prepare your CSV

Your replacement CSV must be saved as:

```
data/raw/sales_data_raw.csv
```

It must contain these **11 required columns** with these exact header names:

| Column | Type | Example |
|---|---|---|
| `Order ID` | Text | ORD-00123 |
| `Order Date` | Date | 2024-03-15 or 15/03/2024 |
| `Customer ID` | Text | CUST-4471 |
| `Customer Segment` | Text | Consumer, Corporate, Home Office, Small Business |
| `Product` | Text | Laptop |
| `Category` | Text | Technology, Furniture, Office Supplies |
| `City` | Text | New York |
| `State` | Text | New York |
| `Quantity` | Number | 3 |
| `Revenue` | Number | 1250.00 |
| `Cost` | Number | 980.00 |

**Notes:**
- `Profit` is recalculated automatically — do not include it
- `Order Date` accepts any common format (YYYY-MM-DD, MM/DD/YYYY, DD-MM-YYYY)
- Rows with missing Order ID, Order Date, Revenue, Cost, or Quantity are dropped automatically
- Rows with non-numeric Revenue, Cost, or Quantity are dropped with a warning
- Optional columns (City, State, Customer Segment) default to `"Unknown"` if blank

### Step 2 — Run the three pipeline scripts in order

```bash
# Clean the new CSV and regenerate the processed file
python scripts/clean_sales_data.py

# Reload the SQLite database with the new cleaned data
python scripts/load_to_sqlite.py

# Re-run all SQL queries and export fresh report CSVs
python scripts/run_sql_analysis.py
```

The cleaning script validates your CSV before doing anything. If a required column is missing
it will stop immediately and tell you exactly which column to fix:

```
  ERROR: Required column(s) missing from your CSV:
    - Revenue
    - Quantity

  Your columns  : ['Order ID', 'Order Date', 'Sales', ...]
  Required      : ['Order ID', 'Order Date', ..., 'Revenue', 'Cost', 'Quantity']

  Fix: rename your column headers to match and re-run.
```

### Step 3 — Refresh the Power BI dashboard

Open `dashboard/Sales_Analytics_Dashboard.pbix` in Power BI Desktop, then:

```
Home tab → Refresh
```

Every visual on the dashboard updates to reflect the new data. No other changes needed —
the data source path is already configured to point at `data/processed/sales_data_clean.csv`.

### What updates automatically

| Component | Updates after Refresh? |
|---|---|
| KPI cards (Revenue, Profit, Orders, AOV) | Yes |
| Monthly Revenue Trend line chart | Yes |
| Revenue by Category bar chart | Yes |
| Top 5 Products bar chart | Yes |
| Revenue by State bar chart | Yes |
| Revenue by Segment donut chart | Yes |
| Year / Category / Segment slicers | Yes — shows years from your new data |
| `reports/*.csv` | Yes — regenerated by `run_sql_analysis.py` |

---

## Skills Demonstrated

- **Python & Pandas:** data generation, cleaning, type conversion, feature engineering, and file I/O
- **SQL:** aggregation, filtering, GROUP BY, ORDER BY, LIMIT, DIVIDE guards, and multi-dimension queries in SQLite
- **Power BI:** DAX measures, KPI cards, line/bar/donut charts, slicers, canvas formatting, and interactive filtering
- **Data storytelling:** translating query results into five business-ready insights with supporting numbers
- **Project structure:** end-to-end pipeline with reproducible scripts, a clean folder hierarchy, and documented code

---

## What I Learned

- Raw data is rarely clean — even a synthetically generated dataset requires type conversion, derived columns, and validation before it can be queried correctly.
- SQL and Python are complementary, not interchangeable. Pandas is better for row-level transformations; SQL is better for aggregations and answering specific business questions quickly.
- A high-revenue product is not always a high-profit product. Separating revenue from margin analysis is one of the most important distinctions a data analyst can make.
- Dashboard design matters as much as the data. Grouping KPI cards at the top, using consistent colours, and adding slicers for Year/Category/Segment makes a dashboard genuinely usable rather than just decorative.
- Building a project end-to-end — from data generation through cleaning, SQL, and visualisation — gives a much clearer picture of how real analytics pipelines work than studying each tool in isolation.

---

## Author

**Jeet** — aspiring Data Analyst  
Built as a portfolio project to demonstrate end-to-end data analytics and business intelligence skills.
