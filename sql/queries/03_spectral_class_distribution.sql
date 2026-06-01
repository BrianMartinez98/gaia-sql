SELECT
    s.spectral_class,
    c.color_description,
    c.short_description,
    COUNT(*) AS total_stars,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS percentage_of_catalog
FROM clean_stars AS s
JOIN spectral_classes AS c
    ON s.spectral_class = c.spectral_class
GROUP BY s.spectral_class, c.color_description, c.short_description
ORDER BY total_stars DESC;
