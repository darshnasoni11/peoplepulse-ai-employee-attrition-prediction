
from pathlib import Path
import pandas as pd
import numpy as np

# ------------------------------------------------
# 1. LOAD DATASET
# ------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "backend"
    / "data"
    / "employee_data.csv"
)

if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Dataset not found at: {DATA_PATH}\n"
        "Please check your CSV file location and name."
    )

df = pd.read_csv(DATA_PATH)

print("=" * 60)
print("PEOPLEPULSE AI - EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# ------------------------------------------------
# 2. BASIC DATASET INFORMATION
# ------------------------------------------------

print("\n1. DATASET SHAPE")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n2. FIRST FIVE RECORDS")
print(df.head())

print("\n3. DATASET INFORMATION")
df.info()

# ------------------------------------------------
# 3. MISSING VALUES
# ------------------------------------------------

print("\n4. MISSING VALUE ANALYSIS")

missing_summary = pd.DataFrame({
    "Missing Count": df.isnull().sum(),
    "Missing Percentage": (
        df.isnull().mean() * 100
    ).round(2)
})

missing_summary = missing_summary[
    missing_summary["Missing Count"] > 0
]

if missing_summary.empty:
    print("No missing values found.")
else:
    print(missing_summary)

# ------------------------------------------------
# 4. DUPLICATE RECORDS
# ------------------------------------------------

print("\n5. DUPLICATE RECORD ANALYSIS")

duplicate_count = df.duplicated().sum()

print("Total duplicate rows:", duplicate_count)

# ------------------------------------------------
# 5. DATA TYPES
# ------------------------------------------------

print("\n6. COLUMN DATA TYPES")

print(df.dtypes)

# ------------------------------------------------
# 6. STATISTICAL SUMMARY
# ------------------------------------------------

print("\n7. NUMERICAL STATISTICAL SUMMARY")

print(
    df.describe().T.round(2)
)

# ------------------------------------------------
# 7. TARGET VARIABLE ANALYSIS
# ------------------------------------------------

print("\n8. ATTRITION DISTRIBUTION")

if "Attrition" in df.columns:

    print(df["Attrition"].value_counts())

    print("\nAttrition Percentage:")

    print(
        (df["Attrition"].value_counts(normalize=True) * 100)
        .round(2)
    )

else:
    print("Target column Attrition not found.")

# ------------------------------------------------
# 8. CONSTANT FEATURES
# ------------------------------------------------

print("\n9. CONSTANT FEATURES")

constant_features = [
    column
    for column in df.columns
    if df[column].nunique(dropna=False) == 1
]

print(constant_features)

print("\n" + "=" * 60)
print("INITIAL EDA COMPLETED SUCCESSFULLY")
print("=" * 60)
