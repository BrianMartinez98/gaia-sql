from __future__ import annotations

import numpy as np
import pandas as pd


def spectral_class_from_temperature(teff: float) -> str:
    """Return an approximate stellar spectral class from temperature in Kelvin.

    The thresholds are simplified educational ranges. They are useful for
    SQL/ML practice, not for scientific-grade stellar classification.
    """
    if pd.isna(teff):
        return "unknown"
    if teff >= 30000:
        return "O"
    if teff >= 10000:
        return "B"
    if teff >= 7500:
        return "A"
    if teff >= 6000:
        return "F"
    if teff >= 5200:
        return "G"
    if teff >= 3700:
        return "K"
    return "M"


def absolute_magnitude_from_parallax(apparent_mag: pd.Series, parallax_mas: pd.Series) -> pd.Series:
    """Compute absolute magnitude from apparent magnitude and parallax in milliarcseconds.

    Formula with parallax in mas:
        M = m + 5 * log10(parallax_mas) - 10
    """
    return apparent_mag + 5 * np.log10(parallax_mas) - 10


def prepare_gaia_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Clean a Gaia-like dataframe and add derived fields."""
    required = [
        "source_id",
        "ra",
        "dec",
        "parallax",
        "parallax_error",
        "parallax_over_error",
        "phot_g_mean_mag",
        "bp_rp",
        "bp_g",
        "g_rp",
        "teff_gspphot",
        "logg_gspphot",
        "mh_gspphot",
    ]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    clean = df.dropna(subset=required).copy()
    clean = clean[clean["parallax"] > 0].copy()

    clean["absolute_g_mag"] = absolute_magnitude_from_parallax(
        clean["phot_g_mean_mag"], clean["parallax"]
    )
    clean["spectral_class"] = clean["teff_gspphot"].apply(spectral_class_from_temperature)

    ordered = required + ["absolute_g_mag", "spectral_class"]
    return clean[ordered].sort_values("source_id").reset_index(drop=True)
