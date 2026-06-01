DROP TABLE IF EXISTS stars;
DROP TABLE IF EXISTS spectral_classes;

CREATE TABLE stars (
    source_id INTEGER PRIMARY KEY,
    ra REAL NOT NULL,
    dec REAL NOT NULL,
    parallax REAL NOT NULL,
    parallax_error REAL NOT NULL,
    parallax_over_error REAL NOT NULL,
    phot_g_mean_mag REAL NOT NULL,
    bp_rp REAL NOT NULL,
    bp_g REAL NOT NULL,
    g_rp REAL NOT NULL,
    teff_gspphot REAL NOT NULL,
    logg_gspphot REAL NOT NULL,
    mh_gspphot REAL NOT NULL,
    absolute_g_mag REAL NOT NULL,
    spectral_class TEXT NOT NULL
);

CREATE TABLE spectral_classes (
    spectral_class TEXT PRIMARY KEY,
    min_temperature_k REAL,
    max_temperature_k REAL,
    color_description TEXT NOT NULL,
    short_description TEXT NOT NULL
);

INSERT INTO spectral_classes VALUES
    ('O', 30000, NULL, 'blue', 'Very hot, massive stars'),
    ('B', 10000, 29999, 'blue-white', 'Hot luminous stars'),
    ('A', 7500, 9999, 'white', 'White main-sequence stars'),
    ('F', 6000, 7499, 'yellow-white', 'Moderately hot stars'),
    ('G', 5200, 5999, 'yellow', 'Sun-like temperature range'),
    ('K', 3700, 5199, 'orange', 'Cooler orange stars'),
    ('M', NULL, 3699, 'red', 'Cool red stars');
