DROP VIEW IF EXISTS clean_stars;
DROP VIEW IF EXISTS stellar_features;
DROP VIEW IF EXISTS hr_diagram_points;
DROP VIEW IF EXISTS nearby_bright_stars;

CREATE VIEW clean_stars AS
SELECT *
FROM stars
WHERE
    parallax > 0
    AND parallax_over_error >= 10
    AND bp_rp IS NOT NULL
    AND absolute_g_mag IS NOT NULL
    AND spectral_class != 'unknown';

CREATE VIEW stellar_features AS
SELECT
    s.source_id,
    s.ra,
    s.dec,
    s.parallax,
    s.parallax_over_error,
    s.phot_g_mean_mag,
    s.bp_rp,
    s.bp_g,
    s.g_rp,
    s.absolute_g_mag,
    s.teff_gspphot,
    s.logg_gspphot,
    s.mh_gspphot,
    s.spectral_class,
    c.color_description,
    c.short_description
FROM clean_stars AS s
JOIN spectral_classes AS c
    ON s.spectral_class = c.spectral_class;

CREATE VIEW hr_diagram_points AS
SELECT
    source_id,
    spectral_class,
    bp_rp AS color_index,
    absolute_g_mag,
    teff_gspphot
FROM clean_stars;

CREATE VIEW nearby_bright_stars AS
SELECT
    source_id,
    spectral_class,
    parallax,
    phot_g_mean_mag,
    absolute_g_mag,
    bp_rp
FROM clean_stars
WHERE parallax >= 5
ORDER BY absolute_g_mag ASC;
