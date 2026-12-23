
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------------------
# 1. LOAD DATASET
# -----------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_PATH = PROJECT_ROOT / "backend" / "data" / "employee_data.csv"

OUTPUT_DIR = PROJECT_ROOT / "backend" / "outputs" / "eda"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

sns.set_theme(style="darkgrid", palette="muted")

print("\nPEOPLEPULSE AI - VISUAL EDA")
print("=" * 50)

# -----------------------------------------
# 2. ATTRITION DISTRIBUTION
# -----------------------------------------

plt.figure(figsize=(7, 5))

sns.countplot(
    data=df,
    x="Attrition",
    order=["No", "Yes"]
)

plt.title("Employee Attrition Distribution")
plt.xlabel("Attrition")
plt.ylabel("Number of Employees")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "01_attrition_distribution.png", dpi=300)
plt.show()

# -----------------------------------------
# 3. AGE VS ATTRITION
# -----------------------------------------

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="Attrition",
    y="Age",
    order=["No", "Yes"]
)

plt.title("Age Distribution by Attrition")
plt.xlabel("Attrition")
plt.ylabel("Employee Age")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "02_age_vs_attrition.png", dpi=300)
plt.show()

# -----------------------------------------
# 4. OVERTIME VS ATTRITION
# -----------------------------------------

overtime_analysis = pd.crosstab(
    df["OverTime"],
    df["Attrition"],
    normalize="index"
).reindex(columns=["No", "Yes"])

print("\nATTRITION RATE BY OVERTIME:")
print((overtime_analysis * 100).round(2))

overtime_analysis.plot(
    kind="bar",
    stacked=True,
    figsize=(8, 5)
)

plt.title("Attrition Distribution by Overtime")
plt.xlabel("Overtime")
plt.ylabel("Proportion of Employees")
plt.legend(title="Attrition")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "03_overtime_vs_attrition.png", dpi=300)
plt.show()

# -----------------------------------------
# 5. JOB SATISFACTION VS ATTRITION
# -----------------------------------------

satisfaction_analysis = pd.crosstab(
    df["JobSatisfaction"],
    df["Attrition"],
    normalize="index"
).reindex(columns=["No", "Yes"])

print("\nATTRITION RATE BY JOB SATISFACTION:")
print((satisfaction_analysis * 100).round(2))

satisfaction_analysis.plot(
    kind="bar",
    stacked=True,
    figsize=(8, 5)
)

plt.title("Attrition by Job Satisfaction")
plt.xlabel("Job Satisfaction Level (1-4)")
plt.ylabel("Proportion of Employees")
plt.legend(title="Attrition")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "04_job_satisfaction.png", dpi=300)
plt.show()

# -----------------------------------------
# 6. CORRELATION ANALYSIS
# -----------------------------------------

numeric_columns = df.select_dtypes(
    include="number"
).columns.tolist()

# Remove constant and identifier columns
excluded_columns = [
    "EmployeeCount",
    "EmployeeNumber",
    "StandardHours"
]

numeric_columns = [
    col for col in numeric_columns
    if col not in excluded_columns
]

correlation_data = df[numeric_columns].copy()

# Encode target: No = 0, Yes = 1
correlation_data["Attrition_Encoded"] = (
    df["Attrition"].map({"No": 0, "Yes": 1})
)

correlation_matrix = correlation_data.corr()

print("\nTOP NUMERICAL CORRELATIONS WITH ATTRITION:")

attrition_corr = (
    correlation_matrix["Attrition_Encoded"]
    .drop("Attrition_Encoded")
    .sort_values(key=abs, ascending=False)
)

print(attrition_corr.head(10).round(3))

# Select 10 strongest correlations
top_features = attrition_corr.head(10).index.tolist()

heatmap_columns = top_features + ["Attrition_Encoded"]

plt.figure(figsize=(12, 9))

sns.heatmap(
    correlation_matrix.loc[
        heatmap_columns,
        heatmap_columns
    ],
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    center=0,
    linewidths=0.5
)

plt.title("Correlation Heatmap - Employee Attrition")

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "05_correlation_heatmap.png", dpi=300)
plt.show()

# -----------------------------------------
# 7. SAVE CORRELATION RESULTS
# -----------------------------------------

attrition_corr.to_csv(
    OUTPUT_DIR / "attrition_correlations.csv"
)

print("\nVisual EDA completed successfully!")
print("All visualizations saved in:", OUTPUT_DIR)
