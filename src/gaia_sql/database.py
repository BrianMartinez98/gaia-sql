from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[2]


def read_sql_file(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def execute_script(connection: sqlite3.Connection, path: Path) -> None:
    connection.executescript(read_sql_file(path))


def create_database(
    csv_path: Path,
    db_path: Path,
    schema_path: Path | None = None,
    views_path: Path | None = None,
    indexes_path: Path | None = None,
) -> None:
    """Create a SQLite database from a processed Gaia CSV file."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    if db_path.exists():
        db_path.unlink()

    schema_path = schema_path or ROOT / "sql" / "schema" / "schema.sql"
    views_path = views_path or ROOT / "sql" / "views" / "views.sql"
    indexes_path = indexes_path or ROOT / "sql" / "indexes" / "indexes.sql"

    df = pd.read_csv(csv_path)

    with sqlite3.connect(db_path) as conn:
        execute_script(conn, schema_path)
        df.to_sql("stars", conn, if_exists="append", index=False)
        execute_script(conn, views_path)
        execute_script(conn, indexes_path)
        conn.commit()


def run_query(db_path: Path, query: str) -> pd.DataFrame:
    with sqlite3.connect(db_path) as conn:
        return pd.read_sql_query(query, conn)
