"""
Phase 3: Baseline and Ensemble Model Training & Evaluation
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
    confusion_matrix,
    ConfusionMatrixDisplay,
    RocCurveDisplay,
)

# --- Configuration ---
IN_DIR = Path("outputs_phase2")
OUT_DIR = Path("outputs_phase3")
OUT_DIR.mkdir(exist_ok=True)
RANDOM_STATE = 42


def evaluate_predictions(y_true, y_pred, y_prob) -> dict:
    """Compute standard and imbalance-aware classification metrics."""
    return {
        "Accuracy": accuracy_score(y_true, y_pred),
        "Precision": precision_score(y_true, y_pred, zero_division=0),
        "Recall": recall_score(y_true, y_pred, zero_division=0),
        "F1": f1_score(y_true, y_pred, zero_division=0),
        "ROC_AUC": roc_auc_score(y_true, y_prob),
        "PR_AUC": average_precision_score(y_true, y_prob),
    }


def main():
    # Load prepared splits from Phase 2
    X_train_raw = pd.read_csv(IN_DIR / "X_train_raw_features.csv")
    X_test_raw = pd.read_csv(IN_DIR / "X_test_raw_features.csv")
    X_train_scaled = pd.read_csv(IN_DIR / "X_train_scaled.csv")
    X_test_scaled = pd.read_csv(IN_DIR / "X_test_scaled.csv")
    y_train = pd.read_csv(IN_DIR / "y_train.csv").squeeze("columns")
    y_test = pd.read_csv(IN_DIR / "y_test.csv").squeeze("columns")

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)

    models = {
        "LogisticRegression (Baseline)": (
            LogisticRegression(max_iter=1000, random_state=RANDOM_STATE),
            X_train_scaled,
            X_test_scaled,
        ),
        "RandomForest": (
            RandomForestClassifier(
                n_estimators=300,
                random_state=RANDOM_STATE,
                n_jobs=-1,
            ),
            X_train_raw,
            X_test_raw,
        ),
        "HistGradientBoosting": (
            HistGradientBoostingClassifier(
                max_iter=200,
                learning_rate=0.05,
                random_state=RANDOM_STATE,
            ),
            X_train_raw,
            X_test_raw,
        ),
    }

    results_rows = []
    fitted_models = {}

    for name, (clf, X_tr, X_te) in models.items():
        # 5-fold cross-validation ROC-AUC on training set for stability check
        cv_scores = cross_val_score(clf, X_tr, y_train, cv=cv, scoring="roc_auc")

        # Fit on full training split and evaluate on held-out test split
        clf.fit(X_tr, y_train)
        fitted_models[name] = (clf, X_te)

        y_pred = clf.predict(X_te)
        y_prob = clf.predict_proba(X_te)[:, 1]

        metrics = evaluate_predictions(y_test, y_pred, y_prob)
        metrics["Model"] = name
        metrics["CV_ROC_AUC_Mean"] = cv_scores.mean()
        metrics["CV_ROC_AUC_Std"] = cv_scores.std()
        results_rows.append(metrics)

    results_df = pd.DataFrame(results_rows)[[
        "Model",
        "CV_ROC_AUC_Mean",
        "CV_ROC_AUC_Std",
        "ROC_AUC",
        "PR_AUC",
        "F1",
        "Precision",
        "Recall",
        "Accuracy",
    ]]

    print("\n--- Test & Cross-Validation Performance Summary ---")
    print(results_df.round(4).to_string(index=False))
    results_df.to_csv(OUT_DIR / "model_comparison_metrics.csv", index=False)

    # Save ROC curves on test set
    fig, ax = plt.subplots(figsize=(6, 5))
    for name, (clf, X_te) in fitted_models.items():
        RocCurveDisplay.from_estimator(clf, X_te, y_test, name=name, ax=ax)
    ax.set_title("Test Set ROC Curves")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "roc_curves.png", dpi=200)
    plt.close()

    # Save confusion matrices side by side
    fig, axes = plt.subplots(1, len(fitted_models), figsize=(14, 4))
    for ax, (name, (clf, X_te)) in zip(axes, fitted_models.items()):
        cm = confusion_matrix(y_test, clf.predict(X_te))
        disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=["Inactive (0)", "Active (1)"])
        disp.plot(ax=ax, colorbar=False)
        ax.set_title(name)
    plt.tight_layout()
    plt.savefig(OUT_DIR / "confusion_matrices.png", dpi=200)
    plt.close()

    # Extract Random Forest feature importances for biological interpretation
    rf_model, _ = fitted_models["RandomForest"]
    importances = pd.Series(rf_model.feature_importances_, index=X_train_raw.columns).sort_values(ascending=False)
    print("\n--- Top Physicochemical Descriptors (Random Forest Importance) ---")
    print(importances.round(4).to_string())
    importances.to_csv(OUT_DIR / "rf_feature_importances.csv", header=["importance"])


if __name__ == "__main__":
    main()