# 11_view_join_feature_report

```sql
SELECT
    spectral_class,
    color_description,
    short_description,
    COUNT(*) AS total_stars,
    ROUND(AVG(parallax), 3) AS avg_parallax_mas,
    ROUND(AVG(bp_rp), 3) AS avg_color_index,
    ROUND(AVG(teff_gspphot), 1) AS avg_temperature_k,
    ROUND(AVG(absolute_g_mag), 3) AS avg_absolute_g_mag
FROM stellar_features
GROUP BY spectral_class, color_description, short_description
ORDER BY avg_temperature_k DESC;
```

## Result preview

| spectral_class   | color_description   | short_description          |   total_stars |   avg_parallax_mas |   avg_color_index |   avg_temperature_k |   avg_absolute_g_mag |
|:-----------------|:--------------------|:---------------------------|--------------:|-------------------:|------------------:|--------------------:|---------------------:|
| O                | blue                | Very hot, massive stars    |            18 |              1.045 |            -0.246 |             37932.3 |               -4.003 |
| B                | blue-white          | Hot luminous stars         |            18 |              2.7   |            -0.081 |             17159.3 |               -1.521 |
| A                | white               | White main-sequence stars  |            18 |              2.706 |             0.16  |              8737   |                0.852 |
| F                | yellow-white        | Moderately hot stars       |            18 |              3.885 |             0.474 |              6858.6 |                2.897 |
| G                | yellow              | Sun-like temperature range |            18 |              5.677 |             0.76  |              5608.4 |                5.115 |
| K                | orange              | Cooler orange stars        |            18 |              9.894 |             1.248 |              4533.1 |                6.843 |
| M                | red                 | Cool red stars             |            18 |             19.198 |             2.459 |              3196.3 |                9.009 |
