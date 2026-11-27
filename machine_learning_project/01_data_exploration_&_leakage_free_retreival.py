"""
Phase 2: ChEMBL Data Retrieval, EDA, and Leakage-Free Train/Test Preparation
"""

from pathlib import Path
import numpy as np
import pandas as pd
import requests
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

# Try importing RDKit for exact 2D physicochemical descriptors
try:
    from rdkit import Chem
    from rdkit.Chem import Descriptors, rdMolDescriptors
    HAS_RDKIT = True
except ImportError:
    HAS_RDKIT = False

# --- Configuration ---
TARGET_CHEMBL_ID = "CHEMBL3927"  # Change to any ChEMBL target ID you select
MAX_RECORDS = 3000               # Cap for fast local/Colab execution
RANDOM_STATE = 42
OUT_DIR = Path("outputs_phase2")
OUT_DIR.mkdir(exist_ok=True)


def fetch_chembl_ic50(target_id: str, max_records: int = 3000) -> pd.DataFrame:
    """Fetch IC50 bioactivity records for a given ChEMBL target via REST API."""
    url = "https://www.ebi.ac.uk/chembl/api/data/activity.json"
    params = {
        "target_chembl_id": target_id,
        "standard_type": "IC50",
        "standard_units": "nM",
        "limit": 1000,
        "offset": 0,
    }
    rows = []
    while len(rows) < max_records:
        resp = requests.get(url, params=params, timeout=30)
        resp.raise_for_status()
        payload = resp.json()
        batch = payload.get("activities", [])
        if not batch:
            break
        rows.extend(batch)
        if not payload.get("page_meta", {}).get("next") or len(batch) < params["limit"]:
            break
        params["offset"] += params["limit"]

    df = pd.DataFrame(rows[:max_records])
    keep_cols = [
        "molecule_chembl_id",
        "canonical_smiles",
        "standard_type",
        "standard_relation",
        "standard_value",
        "standard_units",
        "assay_type",
    ]
    existing = [c for c in keep_cols if c in df.columns]
    return df[existing].copy()


def compute_descriptors(df: pd.DataFrame) -> pd.DataFrame:
    """Compute interpretable 2D physicochemical descriptors (RDKit or fallback)."""
    if HAS_RDKIT:
        records = []
        valid_indices = []
        for idx, smi in enumerate(df["canonical_smiles"]):
            mol = Chem.MolFromSmiles(str(smi))
            if mol is None:
                continue
            valid_indices.append(idx)
            records.append({
                "MolWt": Descriptors.MolWt(mol),
                "MolLogP": Descriptors.MolLogP(mol),
                "TPSA": rdMolDescriptors.CalcTPSA(mol),
                "HDonors": rdMolDescriptors.CalcNumHDonors(mol),
                "HAcceptors": rdMolDescriptors.CalcNumHAcceptors(mol),
                "RotatableBonds": rdMolDescriptors.CalcNumRotatableBonds(mol),
                "RingCount": rdMolDescriptors.CalcNumRings(mol),
                "AromaticRings": rdMolDescriptors.CalcNumAromaticRings(mol),
                "HeavyAtomCount": mol.GetNumHeavyAtoms(),
                "FractionCSP3": rdMolDescriptors.CalcFractionCSP3(mol),
            })
        out = df.loc[valid_indices].reset_index(drop=True)
        desc_df = pd.DataFrame(records)
        return pd.concat([out, desc_df], axis=1)
    else:
        print("RDKit not found -> using lightweight SMILES-character fallback descriptors.")
        s = df["canonical_smiles"].astype(str)
        desc_df = pd.DataFrame({
            "SmilesLength": s.str.len(),
            "CarbonCount": s.str.count("C") + s.str.count("c"),
            "NitrogenCount": s.str.count("N") + s.str.count("n"),
            "OxygenCount": s.str.count("O") + s.str.count("o"),
            "FluorineCount": s.str.count("F"),
            "SulfurCount": s.str.count("S") + s.str.count("s"),
            "RingDigits": s.str.count(r"\d"),
            "AromaticLowercase": s.str.count(r"[a-z]"),
        })
        return pd.concat([df.reset_index(drop=True), desc_df], axis=1)


def main():
    print(f"Fetching IC50 records for {TARGET_CHEMBL_ID}...")
    raw_df = fetch_chembl_ic50(TARGET_CHEMBL_ID, MAX_RECORDS)
    print(f"Raw rows fetched: {len(raw_df)}")

    # Filter exact measurements with positive IC50 values and non-null SMILES
    df = raw_df.dropna(subset=["molecule_chembl_id", "canonical_smiles", "standard_value"]).copy()
    if "standard_relation" in df.columns:
        df = df[df["standard_relation"] == "="]
    df["standard_value"] = pd.to_numeric(df["standard_value"], errors="coerce")
    df = df[df["standard_value"] > 0].copy()

    # Convert IC50 (nM) to pIC50 = -log10(IC50 in M) = 9 - log10(IC50 in nM)
    df["pIC50"] = 9.0 - np.log10(df["standard_value"])

    # Aggregate duplicate compounds by median pIC50 and first SMILES
    agg_df = (
        df.groupby("molecule_chembl_id", as_index=False)
        .agg({"canonical_smiles": "first", "pIC50": "median"})
    )

    # Define binary bioactivity label: active (pIC50 >= 6.0) vs inactive (pIC50 <= 5.0)
    def label_activity(pic50):
        if pic50 >= 6.0:
            return 1
        elif pic50 <= 5.0:
            return 0
        return np.nan

    agg_df["target"] = agg_df["pIC50"].apply(label_activity)
    before_drop = len(agg_df)
    curated_df = agg_df.dropna(subset=["target"]).copy()
    curated_df["target"] = curated_df["target"].astype(int)
    print(f"Unique compounds before dropping intermediate potencies: {before_drop}")
    print(f"Curated compounds (active=1, inactive=0): {len(curated_df)}")

    # Compute descriptors
    feat_df = compute_descriptors(curated_df)
    feature_cols = [
        c for c in feat_df.columns
        if c not in {"molecule_chembl_id", "canonical_smiles", "pIC50", "target"}
    ]

    # --- EDA Summary ---
    print("\n--- Class Distribution ---")
    counts = feat_df["target"].value_counts()
    print(counts)
    print(f"Positive (active) fraction: {feat_df['target'].mean():.3f}")

    print("\n--- Missing Values in Features ---")
    print(feat_df[feature_cols].isna().sum())

    print("\n--- Descriptor Summary Statistics ---")
    print(feat_df[feature_cols].describe().T[["mean", "std", "min", "50%", "max"]].round(2))

    # Plot 1: Class Balance
    plt.figure(figsize=(5, 4))
    sns.countplot(x="target", data=feat_df)
    plt.xticks([0, 1], ["Inactive (0)", "Active (1)"])
    plt.title(f"Class Balance ({TARGET_CHEMBL_ID})")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "class_balance.png", dpi=200)
    plt.close()

    # Plot 2: Feature Correlation Heatmap
    plt.figure(figsize=(9, 7))
    corr = feat_df[feature_cols].corr()
    sns.heatmap(corr, annot=False, cmap="coolwarm", center=0)
    plt.title("Feature Correlation Matrix")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "feature_correlation.png", dpi=200)
    plt.close()

    # --- Leakage-Free Train/Test Split & Preprocessing ---
    # Notice: raw potency ('pIC50') and IDs/SMILES are excluded from X
    feat_df = feat_df.dropna(subset=feature_cols + ["target"]).copy()
    feat_df["target"] = feat_df["target"].astype(int)
    X = feat_df[feature_cols].copy()
    y = feat_df["target"].copy()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, stratify=y, random_state=RANDOM_STATE
    )

    imputer = SimpleImputer(strategy="median")
    scaler = StandardScaler()

    # Fit ONLY on training data to avoid data leakage
    X_train_scaled = pd.DataFrame(
        scaler.fit_transform(imputer.fit_transform(X_train)),
        columns=feature_cols,
        index=X_train.index,
    )
    X_test_scaled = pd.DataFrame(
        scaler.transform(imputer.transform(X_test)),
        columns=feature_cols,
        index=X_test.index,
    )

    # Save prepared datasets for Phase 3 & Phase 4
    X_train.to_csv(OUT_DIR / "X_train_raw_features.csv", index=False)
    X_test.to_csv(OUT_DIR / "X_test_raw_features.csv", index=False)
    X_train_scaled.to_csv(OUT_DIR / "X_train_scaled.csv", index=False)
    X_test_scaled.to_csv(OUT_DIR / "X_test_scaled.csv", index=False)
    y_train.to_csv(OUT_DIR / "y_train.csv", index=False)
    y_test.to_csv(OUT_DIR / "y_test.csv", index=False)
    curated_df.to_csv(OUT_DIR / "curated_compounds.csv", index=False)

    print(f"\nSaved EDA plots and train/test splits to '{OUT_DIR}/'")
    print(f"Train shape: {X_train.shape}, Test shape: {X_test.shape}")


if __name__ == "__main__":
    main()