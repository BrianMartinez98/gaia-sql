# 09_class_summary_with_having

```sql
SELECT
    spectral_class,
    COUNT(*) AS total_stars,
    ROUND(AVG(teff_gspphot), 1) AS avg_temperature_k,
    ROUND(AVG(absolute_g_mag), 3) AS avg_absolute_g_mag,
    ROUND(AVG(mh_gspphot), 3) AS avg_metallicity_feh
FROM clean_stars
GROUP BY spectral_class
HAVING COUNT(*) >= 10
ORDER BY avg_temperature_k DESC;
```

## Result preview

| spectral_class   |   total_stars |   avg_temperature_k |   avg_absolute_g_mag |   avg_metallicity_feh |
|:-----------------|--------------:|--------------------:|---------------------:|----------------------:|
| O                |            18 |             37932.3 |               -4.003 |                 0.102 |
| B                |            18 |             17159.3 |               -1.521 |                -0.098 |
| A                |            18 |              8737   |                0.852 |                -0.112 |
| F                |            18 |              6858.6 |                2.897 |                -0.011 |
| G                |            18 |              5608.4 |                5.115 |                -0.173 |
| K                |            18 |              4533.1 |                6.843 |                -0.136 |
| M                |            18 |              3196.3 |                9.009 |                -0.046 |
