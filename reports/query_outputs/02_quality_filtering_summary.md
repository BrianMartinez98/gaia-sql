# 02_quality_filtering_summary

```sql
SELECT
    COUNT(*) AS total_rows,
    SUM(CASE WHEN parallax > 0 THEN 1 ELSE 0 END) AS positive_parallax_rows,
    SUM(CASE WHEN parallax_over_error >= 10 THEN 1 ELSE 0 END) AS high_quality_parallax_rows,
    SUM(CASE WHEN bp_rp IS NOT NULL THEN 1 ELSE 0 END) AS rows_with_color,
    SUM(CASE WHEN teff_gspphot IS NOT NULL THEN 1 ELSE 0 END) AS rows_with_temperature,
    ROUND(100.0 * SUM(CASE WHEN parallax_over_error >= 10 THEN 1 ELSE 0 END) / COUNT(*), 2) AS pct_high_quality_parallax
FROM stars;
```

## Result preview

|   total_rows |   positive_parallax_rows |   high_quality_parallax_rows |   rows_with_color |   rows_with_temperature |   pct_high_quality_parallax |
|-------------:|-------------------------:|-----------------------------:|------------------:|------------------------:|----------------------------:|
|          126 |                      126 |                          126 |               126 |                     126 |                         100 |
