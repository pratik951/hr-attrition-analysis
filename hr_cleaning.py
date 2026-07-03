"""
IBM HR Employee Attrition — Data Cleaning Script
Author: Pratik Koli
Tools: Python 3, pandas, numpy
Dataset: 1,530 employee records, 15 columns

Issues fixed:
  - 60 duplicate employee records
  - Inconsistent department casing ('human resources' vs 'Human Resources')
  - Missing values in monthly_income, job_satisfaction, years_at_company
  - Derived risk score and income band columns
"""

import pandas as pd
import numpy as np

# ── 1. LOAD ────────────────────────────────────────────────────
df = pd.read_csv("hr_raw.csv")
print(f"[LOAD]   Raw shape: {df.shape[0]:,} rows × {df.shape[1]} cols")
original_rows = len(df)

# ── 2. REMOVE DUPLICATES ───────────────────────────────────────
before = len(df)
df = df.drop_duplicates()
print(f"[DEDUP]  Removed {before-len(df)} duplicates → {len(df):,} rows remain")

# ── 3. STANDARDISE DEPARTMENT ─────────────────────────────────
df['department'] = df['department'].str.strip().str.title()
print(f"[DEPT]   Standardised casing. Unique: {df['department'].unique()}")

# ── 4. IMPUTE MONTHLY INCOME ──────────────────────────────────
n = df['monthly_income'].isna().sum()
df['monthly_income'] = df['monthly_income'].fillna(
    df.groupby(['department','job_role'])['monthly_income'].transform('median')
)
df['monthly_income'] = df['monthly_income'].fillna(df['monthly_income'].median())
df['monthly_income'] = df['monthly_income'].round(0).astype(int)
print(f"[INCOME] Imputed {n} nulls with dept+role median.")

# ── 5. IMPUTE JOB SATISFACTION ────────────────────────────────
n = df['job_satisfaction'].isna().sum()
df['job_satisfaction'] = df['job_satisfaction'].fillna(
    df['job_satisfaction'].median()
).astype(int)
print(f"[SATIS]  Imputed {n} nulls with median ({df['job_satisfaction'].median():.0f}).")

# ── 6. IMPUTE YEARS AT COMPANY ────────────────────────────────
n = df['years_at_company'].isna().sum()
df['years_at_company'] = df['years_at_company'].fillna(
    df['years_at_company'].median()
).astype(int)
print(f"[YEARS]  Imputed {n} nulls with median.")

# ── 7. DERIVED COLUMNS ────────────────────────────────────────
df['income_band'] = pd.cut(
    df['monthly_income'],
    bins=[0,3000,6000,10000,20000],
    labels=['Low (<$3K)','Mid ($3K–6K)','High ($6K–10K)','Very High (>$10K)']
)
df['attrition_flag'] = (df['attrition'] == 'Yes').astype(int)
df['is_overtime']    = (df['over_time'] == 'Yes').astype(int)
# Simple risk score
df['risk_score'] = (
    (df['job_satisfaction'] <= 2).astype(int) * 2 +
    (df['work_life_balance'] <= 2).astype(int) * 2 +
    df['is_overtime'] +
    (df['business_travel'] == 'Travel_Frequently').astype(int) +
    (df['years_at_company'] <= 2).astype(int)
)
print(f"[DERIVE] Added income_band, attrition_flag, is_overtime, risk_score.")

# ── 8. SUMMARY ────────────────────────────────────────────────
print(f"\n{'='*55}")
print(f"  CLEANING SUMMARY")
print(f"{'='*55}")
print(f"  Original rows      : {original_rows:,}")
print(f"  Duplicates removed : {original_rows-len(df)}")
print(f"  Final rows         : {len(df):,}")
print(f"  Remaining nulls    : {df.isnull().sum().sum()}")
print(f"  Attrition rate     : {df['attrition_flag'].mean()*100:.1f}%")
print(f"  Avg monthly income : ${df['monthly_income'].mean():,.0f}")
print(f"{'='*55}\n")

df.to_csv("hr_cleaned.csv", index=False)
print("[SAVE]   Clean file → hr_cleaned.csv")
