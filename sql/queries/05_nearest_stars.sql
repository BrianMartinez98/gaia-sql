SELECT
    source_id,
    spectral_class,
    ROUND(parallax, 3) AS parallax_mas,
    ROUND(1000.0 / parallax, 2) AS distance_parsec,
    ROUND(phot_g_mean_mag, 3) AS apparent_g_mag,
    ROUND(absolute_g_mag, 3) AS absolute_g_mag
FROM clean_stars
ORDER BY parallax DESC
LIMIT 20;
