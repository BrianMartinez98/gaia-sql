# 10_outlier_candidates_cte

```sql
WITH stats AS (
    SELECT
        AVG(absolute_g_mag) AS mean_mag,
        AVG(absolute_g_mag * absolute_g_mag) - AVG(absolute_g_mag) * AVG(absolute_g_mag) AS variance_mag
    FROM clean_stars
), scored AS (
    SELECT
        s.source_id,
        s.spectral_class,
        s.absolute_g_mag,
        s.bp_rp,
        s.teff_gspphot,
        (s.absolute_g_mag - stats.mean_mag) / SQRT(stats.variance_mag) AS z_absolute_mag
    FROM clean_stars AS s
    CROSS JOIN stats
    WHERE stats.variance_mag > 0
)
SELECT
    source_id,
    spectral_class,
    ROUND(absolute_g_mag, 3) AS absolute_g_mag,
    ROUND(bp_rp, 3) AS bp_rp,
    ROUND(teff_gspphot, 1) AS temperature_k,
    ROUND(z_absolute_mag, 3) AS z_absolute_mag
FROM scored
WHERE ABS(z_absolute_mag) >= 2.0
ORDER BY ABS(z_absolute_mag) DESC
LIMIT 25;
```

## Result preview

|          source_id | spectral_class   |   absolute_g_mag |   bp_rp |   temperature_k |   z_absolute_mag |
|-------------------:|:-----------------|-----------------:|--------:|----------------:|-----------------:|
| 100000000000000111 | M                |           11.889 |   2.871 |          2879.5 |            2.084 |
| 100000000000000124 | M                |           11.873 |   3.025 |          3094   |            2.08  |
| 100000000000000108 | M                |           11.731 |   3.319 |          3459.1 |            2.048 |
