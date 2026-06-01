from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[2]


def dataframe_to_markdown(df: pd.DataFrame, max_rows: int = 25) -> str:
    if df.empty:
        return "No rows returned.\n"
    visible = df.head(max_rows)
    return visible.to_markdown(index=False)


def run_sql_reports(
    db_path: Path,
    queries_dir: Path,
    output_dir: Path,
    max_markdown_rows: int = 25,
) -> list[Path]:
    """Execute every .sql query file and export CSV + Markdown reports."""
    output_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []

    with sqlite3.connect(db_path) as conn:
        for query_file in sorted(queries_dir.glob("*.sql")):
            query = query_file.read_text(encoding="utf-8")
            df = pd.read_sql_query(query, conn)

            csv_path = output_dir / f"{query_file.stem}.csv"
            md_path = output_dir / f"{query_file.stem}.md"

            df.to_csv(csv_path, index=False)
            md_path.write_text(
                f"# {query_file.stem}\n\n"
                f"```sql\n{query.strip()}\n```\n\n"
                f"## Result preview\n\n"
                f"{dataframe_to_markdown(df, max_rows=max_markdown_rows)}\n",
                encoding="utf-8",
            )
            written.extend([csv_path, md_path])

    return written
