# 01_catalog_overview

```sql
SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT source_id) AS unique_sources,
    ROUND(AVG(parallax_over_error), 2) AS avg_parallax_signal_to_noise,
    ROUND(MIN(phot_g_mean_mag), 3) AS brightest_apparent_g,
    ROUND(MAX(phot_g_mean_mag), 3) AS faintest_apparent_g,
    ROUND(MIN(absolute_g_mag), 3) AS brightest_absolute_g,
    ROUND(MAX(absolute_g_mag), 3) AS faintest_absolute_g
FROM stars;
```

## Result preview

|   total_rows |   unique_sources |   avg_parallax_signal_to_noise |   brightest_apparent_g |   faintest_apparent_g |   brightest_absolute_g |   faintest_absolute_g |
|-------------:|-----------------:|-------------------------------:|-----------------------:|----------------------:|-----------------------:|----------------------:|
|          126 |              126 |                          45.86 |                  4.541 |                16.219 |                 -4.904 |                11.889 |
