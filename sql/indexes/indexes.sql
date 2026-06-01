CREATE INDEX IF NOT EXISTS idx_stars_spectral_class
ON stars(spectral_class);

CREATE INDEX IF NOT EXISTS idx_stars_parallax
ON stars(parallax);

CREATE INDEX IF NOT EXISTS idx_stars_absolute_g_mag
ON stars(absolute_g_mag);

CREATE INDEX IF NOT EXISTS idx_stars_bp_rp
ON stars(bp_rp);

CREATE INDEX IF NOT EXISTS idx_stars_temperature
ON stars(teff_gspphot);
