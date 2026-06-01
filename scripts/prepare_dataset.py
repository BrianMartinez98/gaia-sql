from __future__ import annotations

import argparse
from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gaia_sql.features import prepare_gaia_dataframe


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean Gaia data and add derived features.")
    parser.add_argument("--input", type=Path, default=ROOT / "data" / "raw" / "gaia_dr3_stars.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "data" / "processed" / "gaia_stellar_dataset.csv")
    args = parser.parse_args()

    df = pd.read_csv(args.input)
    prepared = prepare_gaia_dataframe(df)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    prepared.to_csv(args.output, index=False)

    print(f"Saved processed dataset to: {args.output}")
    print(f"Shape: {prepared.shape}")
    print("\nSpectral class distribution:")
    print(prepared["spectral_class"].value_counts().sort_index())


if __name__ == "__main__":
    main()
