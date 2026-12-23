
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

from sklearn.model_selection import GridSearchCV, StratifiedKFold

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix,
    roc_curve
)

# ==================================================
# 1. PROJECT PATHS
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "backend" / "data" / "processed"

MODEL_DIR = PROJECT_ROOT / "backend" / "models"

OUTPUT_DIR = PROJECT_ROOT / "backend" / "outputs" / "evaluation"

MODEL_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 65)
print("PEOPLEPULSE AI - MODEL EVALUATION & TUNING")
print("=" * 65)

# ==================================================
# 2. LOAD DATA
# ==================================================

X_train = pd.read_csv(DATA_DIR / "X_train.csv")
X_test = pd.read_csv(DATA_DIR / "X_test.csv")

y_train = pd.read_csv(DATA_DIR / "y_train.csv").squeeze("columns").astype(int)
y_test = pd.read_csv(DATA_DIR / "y_test.csv").squeeze("columns").astype(int)

# ==================================================
# 3. FEATURE TYPES
# ==================================================

numerical_features = X_train.select_dtypes(
    include="number"
).columns.tolist()

categorical_features = X_train.select_dtypes(
    include=["object", "string", "category"]
).columns.tolist()

# ==================================================
# 4. PREPROCESSING
# ==================================================

def create_preprocessor():

    numerical_transformer = StandardScaler()

    categorical_transformer = OneHotEncoder(
        handle_unknown="ignore"
    )

    return ColumnTransformer(
        transformers=[
            ("num", numerical_transformer, numerical_features),
            ("cat", categorical_transformer, categorical_features)
        ]
    )


# ==================================================
# 5. CROSS-VALIDATION
# ==================================================

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# ==================================================
# 6. MODELS AND HYPERPARAMETER GRIDS
# ==================================================

model_configs = {

    "Logistic Regression": {
    "estimator": LogisticRegression(
        alpha=1.0,
        max_iter=3000,
        class_weight="balanced",
        random_state=42
    ),
    "params": {
        "classifier__alpha": [100.0, 10.0, 1.0, 0.1]
    }

    },

    "Decision Tree": {
        "estimator": DecisionTreeClassifier(
            class_weight="balanced",
            random_state=42
        ),
        "params": {
            "classifier__max_depth": [3, 5, 7, None],
            "classifier__min_samples_leaf": [5, 10]
        }
    },

    "Random Forest": {
        "estimator": RandomForestClassifier(
            n_estimators=200,
            class_weight="balanced",
            random_state=42,
            n_jobs=1
        ),
        "params": {
            "classifier__max_depth": [4, 6, 8, None],
            "classifier__min_samples_leaf": [2, 5],
            "classifier__max_features": ["sqrt"]
        }
    }
}

# ==================================================
# 7. GRID SEARCH AND MODEL EVALUATION
# ==================================================

scoring = {
    "precision": "precision",
    "recall": "recall",
    "f1": "f1",
    "roc_auc": "roc_auc"
}

evaluation_results = []
best_models = {}
test_predictions = {}
test_probabilities = {}

for name, config in model_configs.items():

    print("\n" + "=" * 65)
    print("TUNING:", name.upper())
    print("=" * 65)

    pipeline = Pipeline(
        steps=[
            ("preprocessor", create_preprocessor()),
            ("classifier", config["estimator"])
        ]
    )

    grid_search = GridSearchCV(
        estimator=pipeline,
        param_grid=config["params"],
        scoring=scoring,
        refit="f1",
        cv=cv,
        n_jobs=-1,
        return_train_score=True,
        verbose=1
    )

    # Hyperparameter tuning uses training data only
    grid_search.fit(X_train, y_train)

    best_model = grid_search.best_estimator_

    best_models[name] = best_model

    best_index = grid_search.best_index_

    # Cross-validation results
    cv_precision = grid_search.cv_results_[
        "mean_test_precision"
    ][best_index]

    cv_recall = grid_search.cv_results_[
        "mean_test_recall"
    ][best_index]

    cv_f1 = grid_search.cv_results_[
        "mean_test_f1"
    ][best_index]

    cv_auc = grid_search.cv_results_[
        "mean_test_roc_auc"
    ][best_index]

    cv_train_f1 = grid_search.cv_results_[
        "mean_train_f1"
    ][best_index]

    print("\nBEST PARAMETERS:")
    print(grid_search.best_params_)

    print("\nCROSS-VALIDATION RESULTS:")
    print("CV Precision:", round(cv_precision, 4))
    print("CV Recall:", round(cv_recall, 4))
    print("CV F1:", round(cv_f1, 4))
    print("CV ROC-AUC:", round(cv_auc, 4))

    print("CV Training F1:", round(cv_train_f1, 4))

    # ----------------------------------------------
    # FINAL HOLDOUT TEST EVALUATION
    # ----------------------------------------------

    predictions = best_model.predict(X_test)

    probabilities = best_model.predict_proba(X_test)[:, 1]

    test_predictions[name] = predictions
    test_probabilities[name] = probabilities

    test_accuracy = accuracy_score(y_test, predictions)

    test_precision = precision_score(
        y_test,
        predictions,
        zero_division=0
    )

    test_recall = recall_score(
        y_test,
        predictions,
        zero_division=0
    )

    test_f1 = f1_score(
        y_test,
        predictions,
        zero_division=0
    )

    test_auc = roc_auc_score(
        y_test,
        probabilities
    )

    print("\nHOLDOUT TEST RESULTS:")
    print("Accuracy:", round(test_accuracy, 4))
    print("Precision:", round(test_precision, 4))
    print("Recall:", round(test_recall, 4))
    print("F1 Score:", round(test_f1, 4))
    print("ROC-AUC:", round(test_auc, 4))

    print("\nCLASSIFICATION REPORT:")

    print(
        classification_report(
            y_test,
            predictions,
            labels=[0, 1],
            target_names=["Stay (No)", "Leave (Yes)"],
            zero_division=0
        )
    )

    # Save tuned model
    model_filename = name.lower().replace(" ", "_") + "_tuned.pkl"

    joblib.dump(
        best_model,
        MODEL_DIR / model_filename
    )

    evaluation_results.append({
        "Model": name,
        "CV Precision": cv_precision,
        "CV Recall": cv_recall,
        "CV F1": cv_f1,
        "CV ROC-AUC": cv_auc,
        "CV Train F1": cv_train_f1,
        "Test Accuracy": test_accuracy,
        "Test Precision": test_precision,
        "Test Recall": test_recall,
        "Test F1": test_f1,
        "Test ROC-AUC": test_auc
    })


# ==================================================
# 8. FINAL COMPARISON
# ==================================================

results_df = pd.DataFrame(evaluation_results)

results_df = results_df.sort_values(
    by="CV F1",
    ascending=False
)

print("\n" + "=" * 65)
print("TUNED MODEL COMPARISON")
print("=" * 65)

print(results_df.round(4).to_string(index=False))

results_df.to_csv(
    OUTPUT_DIR / "tuned_model_comparison.csv",
    index=False
)


# ==================================================
# 9. CONFUSION MATRIX COMPARISON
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

plt.suptitle("PeoplePulse AI - Tuned Confusion Matrices")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "tuned_confusion_matrices.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ==================================================
# 10. ROC CURVE COMPARISON
# ==================================================

plt.figure(figsize=(9, 6))

for name, probabilities in test_probabilities.items():

    fpr, tpr, thresholds = roc_curve(
        y_test,
        probabilities
    )

    auc_value = roc_auc_score(
        y_test,
        probabilities
    )

    plt.plot(
        fpr,
        tpr,
        label=f"{name} (AUC = {auc_value:.3f})"
    )

plt.plot(
    [0, 1],
    [0, 1],
    linestyle="--",
    label="Random Baseline"
)

plt.title("Tuned Models - ROC Curve")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.legend()

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "tuned_roc_curve.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ==================================================
# 11. COMPLETION
# ==================================================

print("\n" + "=" * 65)
print("MODEL EVALUATION AND TUNING COMPLETED!")
print("=" * 65)

print("\nTuned Models Saved At:")
print(MODEL_DIR)

print("\nEvaluation Results Saved At:")
print(OUTPUT_DIR)
