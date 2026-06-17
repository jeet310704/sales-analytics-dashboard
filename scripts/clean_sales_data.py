"""
Phase 2: Data Cleaning Script
Sales Analytics Dashboard
"""

import pandas as pd
import os

# ─────────────────────────────────────────────
# STEP 1 – Load the raw dataset
# ─────────────────────────────────────────────
# Build a path that works no matter where you run the script from
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_PATH = os.path.join(BASE_DIR, "..", "data", "raw", "sales_data_raw.csv")
CLEAN_PATH = os.path.join(BASE_DIR, "..", "data", "processed", "sales_data_clean.csv")

df = pd.read_csv(RAW_PATH)

# Track original row count so we can report how many rows were removed later
original_row_count = len(df)

print("=" * 55)
print("  SALES DATA CLEANING – Phase 2")
print("=" * 55)

# ─────────────────────────────────────────────
# STEP 2 – Basic exploration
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
df = df.dropna(subset=["Order ID", "Order Date", "Revenue", "Cost"])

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
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%Y-%m-%d")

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
