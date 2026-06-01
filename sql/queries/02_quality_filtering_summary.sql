SELECT
    COUNT(*) AS total_rows,
    SUM(CASE WHEN parallax > 0 THEN 1 ELSE 0 END) AS positive_parallax_rows,
    SUM(CASE WHEN parallax_over_error >= 10 THEN 1 ELSE 0 END) AS high_quality_parallax_rows,
    SUM(CASE WHEN bp_rp IS NOT NULL THEN 1 ELSE 0 END) AS rows_with_color,
    SUM(CASE WHEN teff_gspphot IS NOT NULL THEN 1 ELSE 0 END) AS rows_with_temperature,
    ROUND(100.0 * SUM(CASE WHEN parallax_over_error >= 10 THEN 1 ELSE 0 END) / COUNT(*), 2) AS pct_high_quality_parallax
FROM stars;
