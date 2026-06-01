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
