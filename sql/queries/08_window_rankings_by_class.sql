WITH ranked AS (
    SELECT
        source_id,
        spectral_class,
        absolute_g_mag,
        phot_g_mean_mag,
        parallax,
        ROW_NUMBER() OVER (
            PARTITION BY spectral_class
            ORDER BY absolute_g_mag ASC
        ) AS brightness_rank_within_class
    FROM clean_stars
)
SELECT
    source_id,
    spectral_class,
    ROUND(absolute_g_mag, 3) AS absolute_g_mag,
    ROUND(phot_g_mean_mag, 3) AS apparent_g_mag,
    ROUND(parallax, 3) AS parallax_mas,
    brightness_rank_within_class
FROM ranked
WHERE brightness_rank_within_class <= 5
ORDER BY spectral_class, brightness_rank_within_class;
