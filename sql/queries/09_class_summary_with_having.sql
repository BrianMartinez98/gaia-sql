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
