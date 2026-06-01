from pathlib import Path

import pandas as pd

from gaia_sql.database import create_database, run_query
from gaia_sql.features import prepare_gaia_dataframe
from gaia_sql.reporting import run_sql_reports


ROOT = Path(__file__).resolve().parents[1]


def test_database_build_and_query_reports(tmp_path):
    sample = pd.read_csv(ROOT / "data" / "sample" / "sample_gaia_dr3_stars.csv")
    processed = prepare_gaia_dataframe(sample)
    processed_path = tmp_path / "processed.csv"
    db_path = tmp_path / "gaia.sqlite"
    out_dir = tmp_path / "reports"

    processed.to_csv(processed_path, index=False)
    create_database(processed_path, db_path)

    overview = run_query(db_path, "SELECT COUNT(*) AS n FROM clean_stars")
    assert overview.loc[0, "n"] > 0

    written = run_sql_reports(db_path, ROOT / "sql" / "queries", out_dir)
    assert written
    assert any(path.suffix == ".csv" for path in written)
    assert any(path.suffix == ".md" for path in written)
