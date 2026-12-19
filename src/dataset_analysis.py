from pathlib import Path

import pandas as pd


REPO_ROOT = Path(__file__).parents[1]
DATASET_TYPES = ("collision", "casualty", "vehicle")


def load_dataset(dataset_type):
    dataset_path = REPO_ROOT / "data" / "raw"
    prefix = f"dft-road-casualty-statistics-{dataset_type}"
    return pd.concat(
        [
            pd.read_csv(dataset_path / f"{prefix}-2025.csv"),
            pd.read_csv(dataset_path / f"{prefix}-provisional-2026.csv"),
        ],
        ignore_index=True,
    )


def quality_assessment(dataset_type, df):
    duplicate_rows = int(df.duplicated().sum())
    rows = []
    for column in df.columns:
        values = df[column]
        redacted = values.astype(str).str.contains("REDACTED", regex=False)
        valid = values[values.notna() & ~redacted]
        inferred = pd.api.types.infer_dtype(values)
        is_mixed = "mixed" in inferred
        is_numeric = pd.api.types.is_numeric_dtype(values)
        rows.append({
            "Dataset": dataset_type,
            "Column": column,
            "Datatype": str(values.dtype),
            "Inferred dtype": inferred,
            "Mixed dtype": is_mixed,
            "Python types": ", ".join(t.__name__ for t in values.dropna().map(type).unique()) if is_mixed else "",
            "Min": values.min() if is_numeric else None,
            "Max": values.max() if is_numeric else None,
            "Nulls": int(values.isna().sum()),
            "Missing": int(values.isin(["", "NA", "N/A", "NaN"]).sum()),
            "Deprecated/Unknown": int(values.isin(["", "NA", "N/A", -1, "-1"]).sum()),
            "Redacted": int(redacted.sum()),
            "Column values unique": valid.nunique() == len(valid),
            "Duplicate dataset rows": duplicate_rows,
            "All dataset rows unique": duplicate_rows == 0,
        })
    summary = pd.DataFrame(rows, columns=[
        "Dataset", "Column", "Datatype", "Inferred dtype", "Mixed dtype",
        "Python types", "Min", "Max", "Nulls", "Missing", "Deprecated/Unknown",
        "Redacted", "Column values unique", "Duplicate dataset rows",
        "All dataset rows unique",
    ])
    for bound in ("Min", "Max"):
        summary[bound] = pd.Series([row[bound] for row in rows], dtype=object)
    return summary


def main():
    summary = pd.concat(
        [quality_assessment(dataset_type, load_dataset(dataset_type))
         for dataset_type in DATASET_TYPES],
        ignore_index=True,
    )
    print(summary.to_string(index=False))
    summary.to_csv(REPO_ROOT / "data" / "interim" / "summary.csv", index=False)
    return summary



if __name__ == "__main__":
    main()
