"""Load and validate privacy-safe aggregate dashboard datasets."""

from pathlib import Path

import numpy as np
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA_DIR = PROJECT_ROOT / "data" / "processed"

TOPIC_COLUMNS = [f"topic_{i}" for i in range(1, 8)]

DATASET_SCHEMAS = {
    "topic_distribution": {
        "file": "topic_distribution.csv",
        "columns": ["topic", "review_count", "topic_name", "percentage"],
        "keys": ["topic"],
    },
    "topic_by_rating": {
        "file": "topic_by_rating.csv",
        "columns": ["rating_group", *TOPIC_COLUMNS, "review_count"],
        "keys": ["rating_group"],
    },
    "topic_by_app": {
        "file": "topic_by_app.csv",
        "columns": ["app_name", *TOPIC_COLUMNS, "review_count"],
        "keys": ["app_name"],
    },
    "topic_by_app_rating": {
        "file": "topic_by_app_rating.csv",
        "columns": ["app_name", "rating_group", *TOPIC_COLUMNS, "review_count"],
        "keys": ["app_name", "rating_group"],
    },
    "topic_by_quarter": {
        "file": "topic_by_quarter.csv",
        "columns": ["quarter", *TOPIC_COLUMNS, "review_count", "review_scope"],
        "keys": ["quarter", "review_scope"],
    },
    "topic_by_app_quarter": {
        "file": "topic_by_app_quarter.csv",
        "columns": ["app_name", "quarter", *TOPIC_COLUMNS, "review_count", "review_scope"],
        "keys": ["app_name", "quarter", "review_scope"],
    },
}


def _validate_dataset(name: str, df: pd.DataFrame, schema: dict) -> None:
    """Validate structure, keys, counts, and topic proportions."""

    missing = sorted(set(schema["columns"]) - set(df.columns))
    if missing:
        raise ValueError(f"{name}: missing columns: {missing}")

    if df.empty:
        raise ValueError(f"{name}: dataset is empty.")

    if df.isna().any().any():
        raise ValueError(f"{name}: missing values detected.")

    if df.duplicated(subset=schema["keys"]).any():
        raise ValueError(f"{name}: duplicate dimension keys detected.")

    counts = pd.to_numeric(df["review_count"], errors="coerce")

    if counts.isna().any() or not np.isfinite(counts).all():
        raise ValueError(f"{name}: invalid review counts.")

    if (counts <= 0).any() or not np.allclose(counts, np.round(counts)):
        raise ValueError(f"{name}: review counts must be positive integers.")

    topic_columns = [c for c in TOPIC_COLUMNS if c in df.columns]

    if topic_columns:
        values = df[topic_columns].apply(
            pd.to_numeric, errors="coerce"
        ).to_numpy(dtype=float)

        if not np.isfinite(values).all():
            raise ValueError(f"{name}: invalid topic values.")

        if (values < 0).any() or (values > 100).any():
            raise ValueError(f"{name}: topic values outside 0?100.")

        sums = values.sum(axis=1)
        valid = (
            np.isclose(sums, 1.0, atol=0.01)
            | np.isclose(sums, 100.0, atol=0.1)
        )

        if not valid.all():
            raise ValueError(f"{name}: topic proportions do not sum to 1 or 100.")


def load_dashboard_data(data_dir: Path | str | None = None) -> dict:
    """Load all six aggregate datasets and validate cross-dataset totals."""

    directory = Path(data_dir) if data_dir else DEFAULT_DATA_DIR

    if not directory.is_dir():
        raise FileNotFoundError(f"Processed data directory not found: {directory}")

    datasets = {}

    for name, schema in DATASET_SCHEMAS.items():
        file_path = directory / schema["file"]

        if not file_path.is_file():
            raise FileNotFoundError(f"Required dataset not found: {file_path}")

        df = pd.read_csv(file_path)
        _validate_dataset(name, df, schema)
        datasets[name] = df

    expected_population = 2200
    expected_dissatisfied = 1524

    for name in [
        "topic_distribution",
        "topic_by_rating",
        "topic_by_app",
        "topic_by_app_rating",
    ]:
        total = int(datasets[name]["review_count"].sum())

        if total != expected_population:
            raise ValueError(
                f"{name}: expected {expected_population} reviews, found {total}."
            )

    for name in ["topic_by_quarter", "topic_by_app_quarter"]:
        df = datasets[name]

        all_total = int(
            df.loc[df["review_scope"] == "All reviews", "review_count"].sum()
        )
        dissatisfied_total = int(
            df.loc[
                df["review_scope"] == "Dissatisfied only", "review_count"
            ].sum()
        )

        if all_total != expected_population:
            raise ValueError(
                f"{name}: expected {expected_population} all reviews, found {all_total}."
            )

        if dissatisfied_total != expected_dissatisfied:
            raise ValueError(
                f"{name}: expected {expected_dissatisfied} dissatisfied reviews, "
                f"found {dissatisfied_total}."
            )

    return datasets
