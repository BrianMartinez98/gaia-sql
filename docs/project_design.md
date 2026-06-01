# Project Design

This project is intentionally small enough to understand, but structured like a real data workflow.

## Pipeline

1. Download Gaia DR3 rows with `astroquery`.
2. Save the raw CSV under `data/raw/`.
3. Clean rows and derive `absolute_g_mag` and approximate `spectral_class`.
4. Load the processed CSV into SQLite.
5. Create metadata tables, views, and indexes.
6. Run SQL query files and export reports.

## Why SQLite?

SQLite is lightweight, requires no server setup, and is excellent for portfolio-scale SQL projects. It still supports the important concepts needed here: schema design, joins, indexes, views, CTEs, CASE expressions, and window functions.

## Why Gaia?

Gaia is a realistic tabular dataset with numeric features that are meaningful for filtering, grouping, ranking, and summarizing. This makes it more interesting than toy business tables while still being manageable for beginner/intermediate SQL practice.
