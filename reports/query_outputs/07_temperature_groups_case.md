# 07_temperature_groups_case

```sql
SELECT
    CASE
        WHEN teff_gspphot >= 10000 THEN 'hot_10000k_plus'
        WHEN teff_gspphot >= 6000 THEN 'medium_6000k_to_9999k'
        WHEN teff_gspphot >= 3700 THEN 'cool_3700k_to_5999k'
        ELSE 'very_cool_below_3700k'
    END AS temperature_group,
    COUNT(*) AS total_stars,
    ROUND(AVG(bp_rp), 3) AS avg_bp_rp,
    ROUND(AVG(absolute_g_mag), 3) AS avg_absolute_g_mag,
    ROUND(AVG(logg_gspphot), 3) AS avg_logg
FROM clean_stars
GROUP BY temperature_group
ORDER BY avg_bp_rp ASC;
```

## Result preview

| temperature_group     |   total_stars |   avg_bp_rp |   avg_absolute_g_mag |   avg_logg |
|:----------------------|--------------:|------------:|---------------------:|-----------:|
| hot_10000k_plus       |            36 |      -0.164 |               -2.762 |      4.233 |
| medium_6000k_to_9999k |            36 |       0.317 |                1.874 |      4.478 |
| cool_3700k_to_5999k   |            36 |       1.004 |                5.979 |      4.636 |
| very_cool_below_3700k |            18 |       2.459 |                9.009 |      4.936 |
