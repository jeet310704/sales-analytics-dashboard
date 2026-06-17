"""
Phase 3 – Step 2: Run SQL Queries and Export Results to CSV
Sales Analytics Dashboard

This script connects to the SQLite database, runs each business
analysis query, prints a preview, and saves the result as a CSV
in reports/ so the findings are ready for Power BI or a slide deck.
"""

import sqlite3
import pandas as pd
import os

# ─────────────────────────────────────────────
# STEP 1 – Define paths
# ─────────────────────────────────────────────
BASE_DIR    = os.path.dirname(os.path.abspath(__file__))
DB_PATH     = os.path.normpath(os.path.join(BASE_DIR, "..", "database", "sales_analytics.db"))
REPORTS_DIR = os.path.normpath(os.path.join(BASE_DIR, "..", "reports"))

os.makedirs(REPORTS_DIR, exist_ok=True)

# ─────────────────────────────────────────────
# STEP 2 – Connect to the database
# ─────────────────────────────────────────────
conn = sqlite3.connect(DB_PATH)
print(f"Connected to: {DB_PATH}\n")

# ─────────────────────────────────────────────
# Helper: run a query, print a preview, save CSV
# ─────────────────────────────────────────────
def run_and_save(query, filename, label):
    """Execute SQL query, save result as CSV, print a preview."""
    df = pd.read_sql_query(query, conn)
    path = os.path.join(REPORTS_DIR, filename)
    df.to_csv(path, index=False)
    print(f"[{label}]")
    print(df.to_string(index=False))
    print(f"  -> Saved: reports/{filename}\n")
    return df


print("=" * 60)
print("  SALES ANALYTICS – SQL QUERY RESULTS")
print("=" * 60 + "\n")

# ─────────────────────────────────────────────
# SECTION 1 – Overall KPIs
# Four numbers every dashboard starts with.
# ─────────────────────────────────────────────
kpi_query = """
    SELECT
        COUNT(*)                         AS Total_Orders,
        ROUND(SUM(Revenue), 2)           AS Total_Revenue,
        ROUND(SUM(Profit), 2)            AS Total_Profit,
        ROUND(AVG(Revenue), 2)           AS Avg_Order_Value,
        ROUND(AVG("Profit Margin %"), 2) AS Avg_Profit_Margin_Pct
    FROM sales
"""
run_and_save(kpi_query, "kpi_summary.csv", "KPI Summary")

# ─────────────────────────────────────────────
# SECTION 2 – Monthly revenue & profit trend
# Rows sorted by Month-Year so the chart reads
# chronologically left-to-right.
# ─────────────────────────────────────────────
monthly_query = """
    SELECT
        "Month-Year"                     AS Month_Year,
        COUNT(*)                         AS Orders,
        ROUND(SUM(Revenue), 2)           AS Monthly_Revenue,
        ROUND(SUM(Profit), 2)            AS Monthly_Profit,
        ROUND(AVG("Profit Margin %"), 2) AS Avg_Profit_Margin_Pct
    FROM sales
    GROUP BY "Month-Year"
    ORDER BY "Month-Year"
"""
run_and_save(monthly_query, "monthly_revenue.csv", "Monthly Revenue & Profit Trend")

# ─────────────────────────────────────────────
# SECTION 3 – Category performance
# Revenue, cost, profit, and margin per category.
# ─────────────────────────────────────────────
category_query = """
    SELECT
        Category,
        COUNT(*)                            AS Orders,
        ROUND(SUM(Revenue), 2)              AS Total_Revenue,
        ROUND(SUM(Cost), 2)                 AS Total_Cost,
        ROUND(SUM(Profit), 2)               AS Total_Profit,
        ROUND(AVG("Profit Margin %"), 2)    AS Avg_Profit_Margin_Pct
    FROM sales
    GROUP BY Category
    ORDER BY Total_Revenue DESC
"""
run_and_save(category_query, "category_performance.csv", "Category Performance")

# ─────────────────────────────────────────────
# SECTION 4 – Top 5 products by revenue
# ─────────────────────────────────────────────
top_products_query = """
    SELECT
        Product,
        Category,
        COUNT(*)                            AS Orders,
        SUM(Quantity)                       AS Units_Sold,
        ROUND(SUM(Revenue), 2)              AS Total_Revenue,
        ROUND(SUM(Profit), 2)               AS Total_Profit,
        ROUND(AVG("Profit Margin %"), 2)    AS Avg_Profit_Margin_Pct
    FROM sales
    GROUP BY Product, Category
    ORDER BY Total_Revenue DESC
    LIMIT 5
"""
run_and_save(top_products_query, "top_products.csv", "Top 5 Products by Revenue")

# ─────────────────────────────────────────────
# SECTION 5 – Top 5 cities by revenue
# ─────────────────────────────────────────────
city_query = """
    SELECT
        City,
        State,
        COUNT(*)                        AS Orders,
        ROUND(SUM(Revenue), 2)          AS Total_Revenue,
        ROUND(SUM(Profit), 2)           AS Total_Profit,
        ROUND(AVG("Profit Margin %"), 2) AS Avg_Profit_Margin_Pct
    FROM sales
    GROUP BY City, State
    ORDER BY Total_Revenue DESC
    LIMIT 5
"""
run_and_save(city_query, "city_performance.csv", "Top 5 Cities by Revenue")

# ─────────────────────────────────────────────
# SECTION 6 – Revenue by state (all states)
# ─────────────────────────────────────────────
state_query = """
    SELECT
        State,
        COUNT(*)                         AS Orders,
        ROUND(SUM(Revenue), 2)           AS Total_Revenue,
        ROUND(SUM(Profit), 2)            AS Total_Profit,
        ROUND(AVG("Profit Margin %"), 2) AS Avg_Profit_Margin_Pct
    FROM sales
    GROUP BY State
    ORDER BY Total_Revenue DESC
"""
run_and_save(state_query, "state_performance.csv", "Revenue by State")

# ─────────────────────────────────────────────
# SECTION 7 – Customer segment analysis
# Includes average order value per segment.
# ─────────────────────────────────────────────
segment_query = """
    SELECT
        "Customer Segment"               AS Customer_Segment,
        COUNT(*)                         AS Orders,
        ROUND(SUM(Revenue), 2)           AS Total_Revenue,
        ROUND(SUM(Profit), 2)            AS Total_Profit,
        ROUND(AVG(Revenue), 2)           AS Avg_Order_Value,
        ROUND(AVG("Profit Margin %"), 2) AS Avg_Profit_Margin_Pct
    FROM sales
    GROUP BY "Customer Segment"
    ORDER BY Total_Revenue DESC
"""
run_and_save(segment_query, "segment_analysis.csv", "Customer Segment Analysis")

# ─────────────────────────────────────────────
# SECTION 8 – Quarterly performance (Year × Quarter)
# ─────────────────────────────────────────────
quarter_query = """
    SELECT
        Year,
        Quarter,
        COUNT(*)                         AS Orders,
        ROUND(SUM(Revenue), 2)           AS Quarterly_Revenue,
        ROUND(SUM(Profit), 2)            AS Quarterly_Profit,
        ROUND(AVG("Profit Margin %"), 2) AS Avg_Profit_Margin_Pct
    FROM sales
    GROUP BY Year, Quarter
    ORDER BY Year, Quarter
"""
run_and_save(quarter_query, "quarterly_performance.csv", "Quarterly Performance")

# ─────────────────────────────────────────────
# SECTION 9 – Year-over-year comparison
# ─────────────────────────────────────────────
yoy_query = """
    SELECT
        Year,
        COUNT(*)                         AS Orders,
        ROUND(SUM(Revenue), 2)           AS Total_Revenue,
        ROUND(SUM(Profit), 2)            AS Total_Profit,
        ROUND(AVG("Profit Margin %"), 2) AS Avg_Profit_Margin_Pct
    FROM sales
    GROUP BY Year
    ORDER BY Year
"""
run_and_save(yoy_query, "year_over_year.csv", "Year-over-Year Comparison")

# ─────────────────────────────────────────────
# SECTION 10 – Profit margin by category
# (clean standalone output for interview demo)
# ─────────────────────────────────────────────
margin_query = """
    SELECT
        Category,
        ROUND(AVG("Profit Margin %"), 2) AS Avg_Profit_Margin_Pct,
        ROUND(MIN("Profit Margin %"), 2) AS Min_Margin,
        ROUND(MAX("Profit Margin %"), 2) AS Max_Margin
    FROM sales
    GROUP BY Category
    ORDER BY Avg_Profit_Margin_Pct DESC
"""
run_and_save(margin_query, "profit_margin_by_category.csv", "Profit Margin by Category")

# ─────────────────────────────────────────────
# Close connection
# ─────────────────────────────────────────────
conn.close()

# ─────────────────────────────────────────────
# Final file list
# ─────────────────────────────────────────────
report_files = sorted(os.listdir(REPORTS_DIR))
print("=" * 60)
print("  REPORTS SAVED")
print("=" * 60)
for f in report_files:
    size_kb = round(os.path.getsize(os.path.join(REPORTS_DIR, f)) / 1024, 1)
    print(f"  reports/{f:<40} {size_kb} KB")
print("=" * 60)
print("\nPhase 3 complete. All query results saved to reports/")
