# SQL Notes

This repository uses SQL beyond simple `SELECT *` examples.

## Concepts used

- `GROUP BY` for distributions and summaries.
- `HAVING` for filtering grouped results.
- `JOIN` to connect stars with spectral class metadata.
- `CASE` to create derived bins in SQL.
- CTEs with `WITH` to break complex analysis into steps.
- Window functions such as `ROW_NUMBER() OVER (...)`.
- Views to encapsulate common filters.
- Indexes to support common lookup and sorting patterns.
- `EXPLAIN QUERY PLAN` to inspect whether SQLite can use indexes.

## Good interview explanation

> I built this to practice SQL on a realistic scientific-style dataset. The project downloads tabular data, cleans it with Python, loads it into SQLite, and runs documented SQL reports using joins, CTEs, views, indexes, and window functions.
