from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gaia_sql.database import create_database


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a SQLite database from the processed Gaia CSV.")
    parser.add_argument("--input", type=Path, default=ROOT / "data" / "processed" / "gaia_stellar_dataset.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "database" / "gaia_stars.sqlite")
    args = parser.parse_args()

    create_database(args.input, args.output)
    print(f"Created database: {args.output}")


if __name__ == "__main__":
    main()
