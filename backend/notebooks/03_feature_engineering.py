
from pathlib import Path
import pandas as pd

from sklearn.model_selection import train_test_split

# ---------------------------------------------
# 1. PROJECT PATHS
# ---------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = (
    PROJECT_ROOT
    / "backend"
    / "data"
    / "employee_data.csv"
)

OUTPUT_DIR = (
    PROJECT_ROOT
    / "backend"
    / "data"
    / "processed"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------
# 2. LOAD DATASET
# ---------------------------------------------

df = pd.read_csv(DATA_PATH)

print("=" * 60)
print("PEOPLEPULSE AI - FEATURE ENGINEERING")
print("=" * 60)

print("\nOriginal Dataset Shape:", df.shape)

# ---------------------------------------------
# 3. REMOVE UNNECESSARY COLUMNS
# ---------------------------------------------

columns_to_drop = [
    "EmployeeCount",
    "EmployeeNumber",
    "Over18",
    "StandardHours"
]

existing_drop_columns = [
    col for col in columns_to_drop
    if col in df.columns
]

df = df.drop(columns=existing_drop_columns)

print("\nRemoved Columns:")
print(existing_drop_columns)

# ---------------------------------------------
# 4. ENCODE TARGET VARIABLE
# ---------------------------------------------

df["Attrition"] = df["Attrition"].map({
    "No": 0,
    "Yes": 1
})

if df["Attrition"].isna().any():
    raise ValueError("Unexpected or missing Attrition labels found.")

print("\nTarget Variable Encoding:")
print("No  = 0")
print("Yes = 1")

# ---------------------------------------------
# 5. SEPARATE FEATURES AND TARGET
# ---------------------------------------------

X = df.drop(columns=["Attrition"])
y = df["Attrition"]

print("\nInput Features Shape:", X.shape)
print("Target Shape:", y.shape)

# ---------------------------------------------
# 6. IDENTIFY FEATURE TYPES
# ---------------------------------------------

numerical_features = X.select_dtypes(
    include="number"
).columns.tolist()

categorical_features = X.select_dtypes(
    include=["object", "string", "category"]
).columns.tolist()

print("\nNumerical Features:", len(numerical_features))
print(numerical_features)

print("\nCategorical Features:", len(categorical_features))
print(categorical_features)

# ---------------------------------------------
# 7. TRAIN TEST SPLIT
# ---------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTRAIN TEST SPLIT")
print("-" * 40)

print("Training Features:", X_train.shape)
print("Testing Features:", X_test.shape)

print("Training Target:", y_train.shape)
print("Testing Target:", y_test.shape)

# ---------------------------------------------
# 8. CHECK CLASS DISTRIBUTION
# ---------------------------------------------

print("\nTRAINING ATTRITION DISTRIBUTION")

print(
    y_train.value_counts()
    .sort_index()
    .rename(index={0: "No (0)", 1: "Yes (1)"})
)

print("\nTESTING ATTRITION DISTRIBUTION")

print(
    y_test.value_counts()
    .sort_index()
    .rename(index={0: "No (0)", 1: "Yes (1)"})
)

# ---------------------------------------------
# 9. SAVE PROCESSED DATA
# ---------------------------------------------

X_train.to_csv(
    OUTPUT_DIR / "X_train.csv",
    index=False
)

X_test.to_csv(
    OUTPUT_DIR / "X_test.csv",
    index=False
)

y_train.to_frame().to_csv(
    OUTPUT_DIR / "y_train.csv",
    index=False
)

y_test.to_frame().to_csv(
    OUTPUT_DIR / "y_test.csv",
    index=False
)

print("\nProcessed files saved successfully!")

print("Output Directory:", OUTPUT_DIR)

print("\n" + "=" * 60)
print("FEATURE ENGINEERING COMPLETED SUCCESSFULLY!")
print("=" * 60)
