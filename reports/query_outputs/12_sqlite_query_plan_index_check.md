# 12_sqlite_query_plan_index_check

```sql
EXPLAIN QUERY PLAN
SELECT
    source_id,
    spectral_class,
    absolute_g_mag
FROM stars
WHERE spectral_class = 'G'
ORDER BY absolute_g_mag ASC
LIMIT 10;
```

## Result preview

|   id |   parent |   notused | detail                                                               |
|-----:|---------:|----------:|:---------------------------------------------------------------------|
|    5 |        0 |         0 | SEARCH stars USING INDEX idx_stars_spectral_class (spectral_class=?) |
|   22 |        0 |         0 | USE TEMP B-TREE FOR ORDER BY                                         |
