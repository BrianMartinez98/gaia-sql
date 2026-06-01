# 03_spectral_class_distribution

```sql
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
```

## Result preview

| spectral_class   | color_description   | short_description          |   total_stars |   percentage_of_catalog |
|:-----------------|:--------------------|:---------------------------|--------------:|------------------------:|
| A                | white               | White main-sequence stars  |            18 |                   14.29 |
| B                | blue-white          | Hot luminous stars         |            18 |                   14.29 |
| F                | yellow-white        | Moderately hot stars       |            18 |                   14.29 |
| G                | yellow              | Sun-like temperature range |            18 |                   14.29 |
| K                | orange              | Cooler orange stars        |            18 |                   14.29 |
| M                | red                 | Cool red stars             |            18 |                   14.29 |
| O                | blue                | Very hot, massive stars    |            18 |                   14.29 |
