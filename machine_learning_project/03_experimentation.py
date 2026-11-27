"""
Phase 4: Independent Controlled Experiments
1) Collinear Feature Pruning (|r| > 0.85 on training split)
2) Class Imbalance Weighting & Tree Regularization (Overfitting vs. Recall check)
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    average_precision_score,
)

# --- Configuration ---
IN_DIR = Path("outputs_phase2")
OUT_DIR = Path("outputs_phase4")
OUT_DIR.mkdir(exist_ok=True)
RANDOM_STATE = 42
CORR_THRESHOLD = 0.85


def get_metrics(model, X_tr, y_tr, X_te, y_te, label: str) -> dict:
    """Compute train ROC-AUC (to monitor overfitting) and test metrics."""
    y_tr_prob = model.predict_proba(X_tr)[:, 1]
    y_te_prob = model.predict_proba(X_te)[:, 1]
    y_te_pred = model.predict(X_te)

    return {
        "Experiment_Run": label,
        "Train_ROC_AUC": roc_auc_score(y_tr, y_tr_prob),
        "Test_ROC_AUC": roc_auc_score(y_te, y_te_prob),
        "Overfit_Gap": roc_auc_score(y_tr, y_tr_prob) - roc_auc_score(y_te, y_te_prob),
        "Test_PR_AUC": average_precision_score(y_te, y_te_prob),
        "Test_F1": f1_score(y_te, y_te_pred, zero_division=0),
        "Test_Precision": precision_score(y_te, y_te_pred, zero_division=0),
        "Test_Recall": recall_score(y_te, y_te_pred, zero_division=0),
        "Test_Accuracy": accuracy_score(y_te, y_te_pred),
    }


def find_collinear_features(X_train: pd.DataFrame, threshold: float = 0.85) -> list:
    """Identify redundant features with pairwise |r| > threshold using ONLY X_train."""
    corr_matrix = X_train.corr().abs()
    upper = corr_matrix.where(np.triu(np.ones(corr_matrix.shape), k=1).astype(bool))
    to_drop = [col for col in upper.columns if any(upper[col] > threshold)]
    return to_drop


def main():
    X_train_raw = pd.read_csv(IN_DIR / "X_train_raw_features.csv")
    X_test_raw = pd.read_csv(IN_DIR / "X_test_raw_features.csv")
    X_train_scaled = pd.read_csv(IN_DIR / "X_train_scaled.csv")
    X_test_scaled = pd.read_csv(IN_DIR / "X_test_scaled.csv")
    y_train = pd.read_csv(IN_DIR / "y_train.csv").squeeze("columns")
    y_test = pd.read_csv(IN_DIR / "y_test.csv").squeeze("columns")

    records = []

    # =========================================================================
    # EXPERIMENT 1: Collinear Feature Pruning (|r| > 0.85)
    # =========================================================================
    dropped_cols = find_collinear_features(X_train_raw, threshold=CORR_THRESHOLD)
    kept_cols = [c for c in X_train_raw.columns if c not in dropped_cols]

    print(f"Experiment 1 — Dropped collinear features (|r| > {CORR_THRESHOLD}): {dropped_cols}")
    print(f"Remaining features ({len(kept_cols)}): {kept_cols}\n")

    # Random Forest: All features vs. Pruned features
    rf_all = RandomForestClassifier(n_estimators=300, random_state=RANDOM_STATE, n_jobs=-1)
    rf_all.fit(X_train_raw, y_train)
    records.append(get_metrics(rf_all, X_train_raw, y_train, X_test_raw, y_test, "Exp1: RF (All Features)"))

    rf_pruned = RandomForestClassifier(n_estimators=300, random_state=RANDOM_STATE, n_jobs=-1)
    rf_pruned.fit(X_train_raw[kept_cols], y_train)
    records.append(get_metrics(rf_pruned, X_train_raw[kept_cols], y_train, X_test_raw[kept_cols], y_test, "Exp1: RF (Pruned |r|>0.85)"))

    # Logistic Regression: All scaled features vs. Pruned scaled features
    lr_all = LogisticRegression(max_iter=1000, random_state=RANDOM_STATE)
    lr_all.fit(X_train_scaled, y_train)
    records.append(get_metrics(lr_all, X_train_scaled, y_train, X_test_scaled, y_test, "Exp1: LogReg (All Features)"))

    lr_pruned = LogisticRegression(max_iter=1000, random_state=RANDOM_STATE)
    lr_pruned.fit(X_train_scaled[kept_cols], y_train)
    records.append(get_metrics(lr_pruned, X_train_scaled[kept_cols], y_train, X_test_scaled[kept_cols], y_test, "Exp1: LogReg (Pruned |r|>0.85)"))

    # =========================================================================
    # EXPERIMENT 2: Class-Imbalance Weighting & Tree Depth Regularization
    # =========================================================================
    rf_balanced = RandomForestClassifier(
        n_estimators=300,
        class_weight="balanced",
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )
    rf_balanced.fit(X_train_raw, y_train)
    records.append(get_metrics(rf_balanced, X_train_raw, y_train, X_test_raw, y_test, "Exp2: RF (class_weight='balanced')"))

    rf_reg_balanced = RandomForestClassifier(
        n_estimators=300,
        max_depth=6,
        min_samples_leaf=5,
        class_weight="balanced",
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )
    rf_reg_balanced.fit(X_train_raw, y_train)
    records.append(get_metrics(rf_reg_balanced, X_train_raw, y_train, X_test_raw, y_test, "Exp2: RF (Regularized + Balanced)"))

    lr_balanced = LogisticRegression(max_iter=1000, class_weight="balanced", random_state=RANDOM_STATE)
    lr_balanced.fit(X_train_scaled, y_train)
    records.append(get_metrics(lr_balanced, X_train_scaled, y_train, X_test_scaled, y_test, "Exp2: LogReg (class_weight='balanced')"))

    exp_df = pd.DataFrame(records)
    print("--- Independent Experiments Comparison ---")
    print(exp_df.round(4).to_string(index=False))
    exp_df.to_csv(OUT_DIR / "experiment_results.csv", index=False)

    # Save visual comparison of Test ROC-AUC, PR-AUC, and F1 across runs
    plot_df = exp_df.set_index("Experiment_Run")[["Test_ROC_AUC", "Test_PR_AUC", "Test_F1"]]
    ax = plot_df.plot(kind="barh", figsize=(9, 5), width=0.75)
    ax.set_xlabel("Score")
    ax.set_xlim(0, 1.05)
    ax.set_title("Controlled Experiments: Discrimination & F1 Comparison")
    ax.legend(loc="lower right")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "experiment_comparison.png", dpi=200)
    plt.close()

    # Save dropped feature log for documentation
    with open(OUT_DIR / "dropped_collinear_features.txt", "w") as f:
        f.write(f"Correlation threshold: |r| > {CORR_THRESHOLD}\n")
        f.write(f"Dropped features: {dropped_cols}\n")
        f.write(f"Retained features: {kept_cols}\n")


if __name__ == "__main__":
    main()