SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT source_id) AS unique_sources,
    ROUND(AVG(parallax_over_error), 2) AS avg_parallax_signal_to_noise,
    ROUND(MIN(phot_g_mean_mag), 3) AS brightest_apparent_g,
    ROUND(MAX(phot_g_mean_mag), 3) AS faintest_apparent_g,
    ROUND(MIN(absolute_g_mag), 3) AS brightest_absolute_g,
    ROUND(MAX(absolute_g_mag), 3) AS faintest_absolute_g
FROM stars;
