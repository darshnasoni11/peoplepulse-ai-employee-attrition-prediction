
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix,
    roc_curve,
    auc
)

# ==================================================
# 1. PROJECT PATHS
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "backend" / "data" / "processed"
MODEL_DIR = PROJECT_ROOT / "backend" / "models"
OUTPUT_DIR = PROJECT_ROOT / "backend" / "outputs" / "models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 65)
print("PEOPLEPULSE AI - MACHINE LEARNING MODEL TRAINING")
print("=" * 65)

# ==================================================
# 2. LOAD TRAINING AND TESTING DATA
# ==================================================

X_train = pd.read_csv(DATA_DIR / "X_train.csv")
X_test = pd.read_csv(DATA_DIR / "X_test.csv")

y_train = pd.read_csv(DATA_DIR / "y_train.csv").squeeze("columns")
y_test = pd.read_csv(DATA_DIR / "y_test.csv").squeeze("columns")

y_train = y_train.astype(int)
y_test = y_test.astype(int)

print("\nDATA LOADED SUCCESSFULLY")

print("Training Shape:", X_train.shape)
print("Testing Shape:", X_test.shape)

# ==================================================
# 3. IDENTIFY FEATURE TYPES
# ==================================================

numerical_features = X_train.select_dtypes(
    include="number"
).columns.tolist()

categorical_features = X_train.select_dtypes(
    include=["object", "string", "category"]
).columns.tolist()

print("\nNumerical Features:", len(numerical_features))
print("Categorical Features:", len(categorical_features))

# ==================================================
# 4. CREATE PREPROCESSING FUNCTION
# ==================================================

def create_preprocessor():

    numerical_transformer = StandardScaler()

    categorical_transformer = OneHotEncoder(
        handle_unknown="ignore"
    )

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "num",
                numerical_transformer,
                numerical_features
            ),
            (
                "cat",
                categorical_transformer,
                categorical_features
            )
        ]
    )

    return preprocessor

# ==================================================
# 5. DEFINE MACHINE LEARNING MODELS
# ==================================================

models = {

    "Logistic Regression": LogisticRegression(
        max_iter=2000,
        class_weight="balanced",
        random_state=42
    ),

    "Decision Tree": DecisionTreeClassifier(
        max_depth=6,
        min_samples_leaf=5,
        class_weight="balanced",
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=300,
        min_samples_leaf=2,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    )

}

# ==================================================
# 6. TRAIN AND EVALUATE MODELS
# ==================================================

results = []
trained_models = {}
test_predictions = {}

for name, classifier in models.items():

    print("\n" + "=" * 65)
    print("TRAINING:", name.upper())
    print("=" * 65)

    # Create complete preprocessing + model pipeline
    pipeline = Pipeline(
        steps=[
            ("preprocessor", create_preprocessor()),
            ("classifier", classifier)
        ]
    )

    # Train model
    pipeline.fit(X_train, y_train)

    print("Model Training Completed!")

    # Training predictions
    train_predictions = pipeline.predict(X_train)

    # Testing predictions
    predictions = pipeline.predict(X_test)

    # Probability of Attrition = Yes
    probabilities = pipeline.predict_proba(X_test)[:, 1]

    test_predictions[name] = predictions

    # ----------------------------------------------
    # MODEL METRICS
    # ----------------------------------------------

    train_accuracy = accuracy_score(
        y_train,
        train_predictions
    )

    accuracy = accuracy_score(
        y_test,
        predictions
    )

    precision = precision_score(
        y_test,
        predictions,
        pos_label=1,
        zero_division=0
    )

    recall = recall_score(
        y_test,
        predictions,
        pos_label=1,
        zero_division=0
    )

    f1 = f1_score(
        y_test,
        predictions,
        pos_label=1,
        zero_division=0
    )

    roc_auc = roc_auc_score(
        y_test,
        probabilities
    )

    # ----------------------------------------------
    # DISPLAY RESULTS
    # ----------------------------------------------

    print("\nTRAIN ACCURACY:", round(train_accuracy, 4))

    print("\nTEST ACCURACY:", round(accuracy, 4))

    print("PRECISION (Leave):", round(precision, 4))

    print("RECALL (Leave):", round(recall, 4))

    print("F1 SCORE (Leave):", round(f1, 4))

    print("ROC AUC:", round(roc_auc, 4))

    print("\nCLASSIFICATION REPORT")

    print(
        classification_report(
            y_test,
            predictions,
            labels=[0, 1],
            target_names=["Stay (No)", "Leave (Yes)"],
            zero_division=0
        )
    )

    # ----------------------------------------------
    # SAVE TRAINED PIPELINE
    # ----------------------------------------------

    model_filename = (
        name.lower().replace(" ", "_") + ".pkl"
    )

    joblib.dump(
        pipeline,
        MODEL_DIR / model_filename
    )

    trained_models[name] = pipeline

    # ----------------------------------------------
    # STORE METRICS
    # ----------------------------------------------

    results.append({
        "Model": name,
        "Train Accuracy": train_accuracy,
        "Test Accuracy": accuracy,
        "Precision (Leave)": precision,
        "Recall (Leave)": recall,
        "F1 Score (Leave)": f1,
        "ROC AUC": roc_auc
    })

# ==================================================
# 7. MODEL COMPARISON
# ==================================================

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by=["F1 Score (Leave)", "ROC AUC"],
    ascending=False
)

print("\n" + "=" * 65)
print("FINAL MODEL COMPARISON")
print("=" * 65)

print(results_df.round(4).to_string(index=False))

results_df.to_csv(
    OUTPUT_DIR / "model_comparison.csv",
    index=False
)

# ==================================================
# 8. CONFUSION MATRIX COMPARISON
# ==================================================

sns.set_theme(style="whitegrid")

fig, axes = plt.subplots(
    1,
    3,
    figsize=(16, 5)
)

for ax, (name, predictions) in zip(
    axes,
    test_predictions.items()
):

    cm = confusion_matrix(
        y_test,
        predictions,
        labels=[0, 1]
    )

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Purples",
        xticklabels=["Stay (0)", "Leave (1)"],
        yticklabels=["Stay (0)", "Leave (1)"],
        ax=ax
    )

    ax.set_title(name)
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")

plt.suptitle(
    "PeoplePulse AI - Confusion Matrix Comparison",
    fontsize=15
)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "confusion_matrix_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==================================================
# 9. ROC CURVE COMPARISON
# ==================================================

plt.figure(figsize=(9, 6))

for name, pipeline in trained_models.items():

    probabilities = pipeline.predict_proba(X_test)[:, 1]

    fpr, tpr, thresholds = roc_curve(
        y_test,
        probabilities
    )

    model_auc = auc(fpr, tpr)

    plt.plot(
        fpr,
        tpr,
        label=f"{name} (AUC = {model_auc:.3f})"
    )

plt.plot(
    [0, 1],
    [0, 1],
    linestyle="--",
    label="Random Baseline"
)

plt.title("ROC Curve - Model Comparison")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")

plt.legend()
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "roc_curve_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# ==================================================
# 10. COMPLETION
# ==================================================

print("\n" + "=" * 65)
print("ALL THREE MODELS TRAINED SUCCESSFULLY!")
print("=" * 65)

print("\nTrained Models Saved At:")
print(MODEL_DIR)

print("\nComparison Results Saved At:")
print(OUTPUT_DIR)

print("\nMODEL TRAINING COMPLETED!")
