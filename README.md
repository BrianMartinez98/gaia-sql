# Gaia SQL Explorer

Personal SQL practice project using Gaia-style stellar catalog data with SQLite, reproducible Python scripts, data cleaning, views, indexes, joins, CTEs, window functions, and query reports.

This repository is designed as a compact data-engineering and SQL portfolio project. It downloads public Gaia DR3 stellar data, prepares a clean machine-learning-friendly table, loads it into SQLite, and runs a set of documented SQL analyses.

> This is a personal learning project. The spectral labels are approximated from Gaia effective temperature estimates and are used for educational SQL/data-analysis practice, not for scientific classification claims.

## What this project demonstrates

- Downloading tabular astronomy data from Gaia DR3 with `astroquery`.
- Cleaning and feature engineering with `pandas` and `numpy`.
- Designing a normalized SQLite database with metadata tables.
- Writing SQL queries using joins, aggregations, CASE expressions, CTEs, views, indexes, and window functions.
- Exporting reproducible query outputs to CSV and Markdown.
- Keeping generated data out of Git while preserving a runnable project structure.

## Repository structure

```text
gaia-sql-explorer/
├── README.md
├── requirements.txt
├── pyproject.toml
├── .gitignore
├── scripts/
│   ├── download_gaia_dr3.py
│   ├── prepare_dataset.py
│   ├── build_database.py
│   ├── run_queries.py
│   └── run_all_sample.py
├── src/gaia_sql/
│   ├── features.py
│   ├── database.py
│   └── reporting.py
├── sql/
│   ├── schema/
│   ├── views/
│   ├── indexes/
│   └── queries/
├── data/
│   ├── sample/
│   ├── raw/
│   └── processed/
├── database/
├── reports/query_outputs/
├── docs/
└── tests/
```

## Quick start with the offline sample

The repository includes a tiny sample dataset so the SQL pipeline can be tested without downloading anything.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python scripts/run_all_sample.py
```

This creates a SQLite database and query outputs from the sample data.

## Full workflow with Gaia DR3 data

```bash
pip install -r requirements.txt

python scripts/download_gaia_dr3.py --limit 20000
python scripts/prepare_dataset.py
python scripts/build_database.py
python scripts/run_queries.py
```

The downloaded and processed CSV files are intentionally ignored by Git:

```text
data/raw/*.csv
data/processed/*.csv
database/*.sqlite
```

This keeps the repository lightweight and reproducible.

## SQL skills covered

| Area | Example |
|---|---|
| Aggregation | star counts by spectral class |
| Filtering | clean parallax and photometry constraints |
| Joins | stars joined with spectral class metadata |
| CASE expressions | color and temperature bins |
| CTEs | reusable intermediate summaries |
| Window functions | ranking stars within each class |
| Views | reusable clean tables and HR diagram points |
| Indexes | common filters on spectral class, parallax, magnitude, and color |
| Reporting | exporting each query result to CSV and Markdown |

## Main data fields

| Column | Meaning |
|---|---|
| `source_id` | Gaia source identifier |
| `ra`, `dec` | sky coordinates |
| `parallax` | parallax in milliarcseconds |
| `phot_g_mean_mag` | apparent G-band magnitude |
| `bp_rp` | Gaia BP-RP color index |
| `absolute_g_mag` | derived absolute G magnitude |
| `teff_gspphot` | Gaia estimated effective temperature |
| `logg_gspphot` | Gaia estimated surface gravity |
| `mh_gspphot` | Gaia estimated metallicity |
| `spectral_class` | approximate class derived from temperature |

## Notes on scientific interpretation

The project uses real Gaia DR3 measurements when the download script is run. However, the `spectral_class` column is an approximate educational label derived from effective temperature ranges. The goal is to practice SQL and data analysis workflows, not to produce a publication-grade astrophysical catalog.
