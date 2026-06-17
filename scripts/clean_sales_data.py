"""
Sales Analytics Dashboard – Data Cleaning Script
-------------------------------------------------
Reusable template: replace data/raw/sales_data_raw.csv with any
sales CSV that contains the required columns, then re-run this
script to regenerate the cleaned dataset, database, and reports.
"""

import sys
import pandas as pd
import os

# ─────────────────────────────────────────────
# STEP 1 – Load the raw dataset
# ─────────────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
RAW_PATH   = os.path.join(BASE_DIR, "..", "data", "raw", "sales_data_raw.csv")
CLEAN_PATH = os.path.join(BASE_DIR, "..", "data", "processed", "sales_data_clean.csv")

df = pd.read_csv(RAW_PATH)

original_row_count = len(df)

print("=" * 55)
print("  SALES DATA CLEANING")
print("=" * 55)

# ─────────────────────────────────────────────
# STEP 2 – Validate input schema
# Runs before any transformation so problems are
# caught immediately with a clear error message.
# ─────────────────────────────────────────────
REQUIRED_COLUMNS = [
    "Order ID", "Order Date", "Customer ID", "Customer Segment",
    "Product", "Category", "City", "State",
    "Quantity", "Revenue", "Cost"
]
NUMERIC_COLUMNS = ["Quantity", "Revenue", "Cost"]

print("\n  Validating input file...")

# 2a – All required columns must be present
missing_cols = [c for c in REQUIRED_COLUMNS if c not in df.columns]
if missing_cols:
    print("\n  ERROR: Required column(s) missing from your CSV:")
    for col in missing_cols:
        print(f"    - {col}")
    print(f"\n  Your columns  : {df.columns.tolist()}")
    print(f"  Required      : {REQUIRED_COLUMNS}")
    print("\n  Fix: rename your column headers to match and re-run.\n")
    sys.exit(1)
print(f"  Column check    : PASSED  ({len(REQUIRED_COLUMNS)} required columns present)")

# 2b – Quantity, Revenue, Cost must be numeric
numeric_issues = []
for col in NUMERIC_COLUMNS:
    original_nulls = int(df[col].isna().sum())
    coerced = pd.to_numeric(df[col], errors="coerce")
    bad_count = int(coerced.isna().sum()) - original_nulls
    if bad_count > 0:
        numeric_issues.append((col, bad_count))
        df[col] = coerced          # replace bad values with NaN; dropped in Step 4

if numeric_issues:
    print("  Numeric check   : WARNING – non-numeric values found (rows will be dropped):")
    for col, count in numeric_issues:
        print(f"    - '{col}': {count} affected row(s)")
else:
    print("  Numeric check   : PASSED  (Quantity, Revenue, Cost are all numeric)")

# 2c – Order Date must be parseable as a date
parsed_dates  = pd.to_datetime(df["Order Date"], errors="coerce")
original_date_nulls = int(df["Order Date"].isna().sum())
unparseable   = int(parsed_dates.isna().sum()) - original_date_nulls
if unparseable > 0:
    print(f"  Date check      : WARNING – {unparseable} row(s) have unparseable dates (will be dropped)")
else:
    print("  Date check      : PASSED  (all Order Date values are valid dates)")

print("  Validation complete.\n")

# ─────────────────────────────────────────────
# STEP 3 – Basic exploration
# (understanding the data before changing it)
# ─────────────────────────────────────────────
print("\n[1] First 5 rows:")
print(df.head())

print(f"\n[2] Dataset shape: {df.shape[0]} rows × {df.shape[1]} columns")

print("\n[3] Column names:")
print(df.columns.tolist())

print("\n[4] Data types:")
print(df.dtypes)

print("\n[5] Missing values per column:")
print(df.isnull().sum())

print(f"\n[6] Duplicate rows: {df.duplicated().sum()}")

# ─────────────────────────────────────────────
# STEP 3 – Remove duplicate rows
# Duplicates can skew totals and averages
# ─────────────────────────────────────────────
duplicates_removed = df.duplicated().sum()
df = df.drop_duplicates()

# ─────────────────────────────────────────────
# STEP 4 – Handle missing values
# For this dataset missing values in key columns
# would make a row unusable, so we drop them.
# In a real project you would investigate first.
# ─────────────────────────────────────────────
missing_before = df.isnull().sum().sum()
df = df.dropna(subset=["Order ID", "Order Date", "Revenue", "Cost", "Quantity"])

# Fill any remaining minor gaps with sensible defaults
df["Customer Segment"] = df["Customer Segment"].fillna("Unknown")
df["City"] = df["City"].fillna("Unknown")
df["State"] = df["State"].fillna("Unknown")
missing_handled = missing_before

# ─────────────────────────────────────────────
# STEP 5 – Convert Order Date to datetime
# Pandas reads dates as plain text by default.
# Converting lets us do date arithmetic later.
# ─────────────────────────────────────────────
# errors="coerce" accepts any parseable date format (YYYY-MM-DD, MM/DD/YYYY, etc.)
# Rows with unparseable dates become NaT and are dropped in the next step
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")

# ─────────────────────────────────────────────
# STEP 6 – Create new date-based columns
# These columns make it easy to group and
# filter data by time period in SQL / Power BI.
# ─────────────────────────────────────────────
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month                        # 1 – 12
df["Month-Year"] = df["Order Date"].dt.to_period("M").astype(str)  # "2023-01"
df["Quarter"] = "Q" + df["Order Date"].dt.quarter.astype(str) # "Q1" … "Q4"

# ─────────────────────────────────────────────
# STEP 7 – Recalculate Profit from source columns
# Always derive Profit from Revenue and Cost
# rather than trusting a pre-calculated column –
# this catches any rounding errors in the raw file.
# ─────────────────────────────────────────────
df["Profit"] = df["Revenue"] - df["Cost"]

# ─────────────────────────────────────────────
# STEP 8 – Add Profit Margin % column
# Profit Margin % = (Profit / Revenue) × 100
# Tells you what percentage of each sale is profit.
# Guard against division by zero with a condition.
# ─────────────────────────────────────────────
df["Profit Margin %"] = (df["Profit"] / df["Revenue"]) * 100
df["Profit Margin %"] = df["Profit Margin %"].where(df["Revenue"] != 0, 0)

# ─────────────────────────────────────────────
# STEP 9 – Round numeric columns to 2 decimals
# Avoids floating-point noise like 12.300000001
# ─────────────────────────────────────────────
df["Revenue"] = df["Revenue"].round(2)
df["Cost"] = df["Cost"].round(2)
df["Profit"] = df["Profit"].round(2)
df["Profit Margin %"] = df["Profit Margin %"].round(2)

# ─────────────────────────────────────────────
# STEP 10 – Final column check
# ─────────────────────────────────────────────
cleaned_row_count = len(df)
new_columns = ["Year", "Month", "Month-Year", "Quarter", "Profit Margin %"]

print("\n[7] Cleaned data types:")
print(df.dtypes)

print("\n[8] Sample of new columns:")
print(df[["Order Date", "Year", "Month", "Month-Year", "Quarter", "Profit", "Profit Margin %"]].head())

# ─────────────────────────────────────────────
# STEP 11 – Save cleaned file
# ─────────────────────────────────────────────
CLEAN_PATH = os.path.normpath(CLEAN_PATH)
df.to_csv(CLEAN_PATH, index=False)

# ─────────────────────────────────────────────
# STEP 12 – Print final summary
# ─────────────────────────────────────────────
print("\n" + "=" * 55)
print("  CLEANING SUMMARY")
print("=" * 55)
print(f"  Original row count      : {original_row_count}")
print(f"  Cleaned row count       : {cleaned_row_count}")
print(f"  Duplicate rows removed  : {duplicates_removed}")
print(f"  Missing values handled  : {missing_handled} total nulls found")
print(f"  New columns added       : {new_columns}")
print(f"  Cleaned file saved to   : {CLEAN_PATH}")
print("=" * 55)
