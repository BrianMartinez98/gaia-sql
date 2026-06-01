EXPLAIN QUERY PLAN
SELECT
    source_id,
    spectral_class,
    absolute_g_mag
FROM stars
WHERE spectral_class = 'G'
ORDER BY absolute_g_mag ASC
LIMIT 10;
