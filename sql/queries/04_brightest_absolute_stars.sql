SELECT
    source_id,
    spectral_class,
    ROUND(absolute_g_mag, 3) AS absolute_g_mag,
    ROUND(phot_g_mean_mag, 3) AS apparent_g_mag,
    ROUND(parallax, 3) AS parallax_mas,
    ROUND(bp_rp, 3) AS bp_rp,
    ROUND(teff_gspphot, 1) AS temperature_k
FROM clean_stars
ORDER BY absolute_g_mag ASC
LIMIT 20;
