# 06_hr_diagram_bins

```sql
WITH color_bins AS (
    SELECT
        CASE
            WHEN bp_rp < 0.0 THEN 'very_blue'
            WHEN bp_rp < 0.5 THEN 'blue_white'
            WHEN bp_rp < 1.0 THEN 'yellow_white'
            WHEN bp_rp < 1.8 THEN 'orange_red'
            ELSE 'very_red'
        END AS color_bin,
        absolute_g_mag
    FROM clean_stars
)
SELECT
    color_bin,
    COUNT(*) AS total_stars,
    ROUND(AVG(absolute_g_mag), 3) AS avg_absolute_g_mag,
    ROUND(MIN(absolute_g_mag), 3) AS brightest_absolute_g,
    ROUND(MAX(absolute_g_mag), 3) AS faintest_absolute_g
FROM color_bins
GROUP BY color_bin
ORDER BY avg_absolute_g_mag ASC;
```

## Result preview

| color_bin    |   total_stars |   avg_absolute_g_mag |   brightest_absolute_g |   faintest_absolute_g |
|:-------------|--------------:|---------------------:|-----------------------:|----------------------:|
| very_blue    |            36 |               -2.762 |                 -4.904 |                -0.118 |
| blue_white   |            30 |                1.678 |                  0.011 |                 3.703 |
| yellow_white |            26 |                4.77  |                  2.164 |                 7.58  |
| orange_red   |            20 |                7.163 |                  5.108 |                11.264 |
| very_red     |            14 |                9.09  |                  7.107 |                11.889 |
