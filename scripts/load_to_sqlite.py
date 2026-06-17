"""
Phase 3 – Step 1: Load Cleaned CSV into SQLite
Sales Analytics Dashboard

Why SQLite?
  SQLite is a file-based database — no server needed.
  It lets us write real SQL on our data and produces
  a .db file you can open in DB Browser for SQLite or
  connect directly to Power BI.
"""

import pandas as pd
import sqlite3
import os

# ─────────────────────────────────────────────
# STEP 1 – Define file paths
# ─────────────────────────────────────────────
BASE_DIR  = os.path.dirname(os.path.abspath(__file__))
CSV_PATH  = os.path.join(BASE_DIR, "..", "data", "processed", "sales_data_clean.csv")
DB_PATH   = os.path.join(BASE_DIR, "..", "database", "sales_analytics.db")

CSV_PATH = os.path.normpath(CSV_PATH)
DB_PATH  = os.path.normpath(DB_PATH)

# ─────────────────────────────────────────────
# STEP 2 – Load the cleaned CSV into Pandas
# ─────────────────────────────────────────────
# parse_dates ensures Order Date is stored as TEXT in SQLite (ISO format)
# which is what SQLite's date functions expect.
df = pd.read_csv(CSV_PATH, parse_dates=["Order Date"])

# Convert datetime back to string so SQLite stores it cleanly as "YYYY-MM-DD"
df["Order Date"] = df["Order Date"].dt.strftime("%Y-%m-%d")

print(f"CSV loaded   : {CSV_PATH}")
print(f"Rows in CSV  : {len(df)}")
print(f"Columns      : {df.columns.tolist()}")

# ─────────────────────────────────────────────
# STEP 3 – Connect to (or create) the database
# sqlite3.connect() creates the .db file if it
# does not already exist.
# ─────────────────────────────────────────────
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

print(f"\nDatabase     : {DB_PATH}")

# ─────────────────────────────────────────────
# STEP 4 – Drop the table if it already exists
# This makes the script safe to re-run: it
# always starts with a fresh, up-to-date table.
# ─────────────────────────────────────────────
cursor.execute("DROP TABLE IF EXISTS sales")

# ─────────────────────────────────────────────
# STEP 5 – Create the sales table
# Each column is typed explicitly so SQL
# aggregations (SUM, AVG) work correctly.
# Column names with spaces need double quotes.
# ─────────────────────────────────────────────
cursor.execute("""
    CREATE TABLE sales (
        "Order ID"           TEXT,
        "Order Date"         TEXT,
        "Customer ID"        TEXT,
        "Customer Segment"   TEXT,
        "Product"            TEXT,
        "Category"           TEXT,
        "City"               TEXT,
        "State"              TEXT,
        "Quantity"           INTEGER,
        "Revenue"            REAL,
        "Cost"               REAL,
        "Profit"             REAL,
        "Year"               INTEGER,
        "Month"              INTEGER,
        "Month-Year"         TEXT,
        "Quarter"            TEXT,
        "Profit Margin %"    REAL
    )
""")

# ─────────────────────────────────────────────
# STEP 6 – Insert all rows from the DataFrame
# if_exists='append' writes rows into the table
# we just created. index=False skips row numbers.
# ─────────────────────────────────────────────
df.to_sql("sales", conn, if_exists="append", index=False)

# ─────────────────────────────────────────────
# STEP 7 – Verify the row count in the database
# ─────────────────────────────────────────────
cursor.execute("SELECT COUNT(*) FROM sales")
db_row_count = cursor.fetchone()[0]

# ─────────────────────────────────────────────
# STEP 8 – Commit and close
# Always commit before closing so writes are saved.
# ─────────────────────────────────────────────
conn.commit()
conn.close()

print("\n" + "=" * 50)
print("  DATABASE LOAD SUMMARY")
print("=" * 50)
print(f"  Table created      : sales")
print(f"  Rows in CSV        : {len(df)}")
print(f"  Rows in database   : {db_row_count}")
print(f"  Load status        : {'SUCCESS' if db_row_count == len(df) else 'MISMATCH – check CSV'}")
print(f"  Database file      : {DB_PATH}")
print("=" * 50)
