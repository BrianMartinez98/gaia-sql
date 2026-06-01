from __future__ import annotations

from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gaia_sql.features import prepare_gaia_dataframe
from gaia_sql.database import create_database
from gaia_sql.reporting import run_sql_reports


def main() -> None:
    sample_raw = ROOT / "data" / "sample" / "sample_gaia_dr3_stars.csv"
    processed = ROOT / "data" / "processed" / "gaia_stellar_dataset.csv"
    db_path = ROOT / "database" / "gaia_stars.sqlite"
    reports = ROOT / "reports" / "query_outputs"

    df = pd.read_csv(sample_raw)
    prepared = prepare_gaia_dataframe(df)
    processed.parent.mkdir(parents=True, exist_ok=True)
    prepared.to_csv(processed, index=False)

    create_database(processed, db_path)
    written = run_sql_reports(db_path, ROOT / "sql" / "queries", reports)

    print(f"Prepared sample dataset: {processed}")
    print(f"Created sample database: {db_path}")
    print(f"Wrote {len(written)} query report files to: {reports}")


if __name__ == "__main__":
    main()
