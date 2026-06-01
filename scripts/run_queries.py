from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from gaia_sql.reporting import run_sql_reports


def main() -> None:
    parser = argparse.ArgumentParser(description="Run SQL query files and export reports.")
    parser.add_argument("--database", type=Path, default=ROOT / "database" / "gaia_stars.sqlite")
    parser.add_argument("--queries", type=Path, default=ROOT / "sql" / "queries")
    parser.add_argument("--output", type=Path, default=ROOT / "reports" / "query_outputs")
    args = parser.parse_args()

    written = run_sql_reports(args.database, args.queries, args.output)
    print(f"Wrote {len(written)} report files to: {args.output}")


if __name__ == "__main__":
    main()
