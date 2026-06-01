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
