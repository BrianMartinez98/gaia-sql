import math

import pandas as pd

from gaia_sql.features import absolute_magnitude_from_parallax, prepare_gaia_dataframe, spectral_class_from_temperature


def test_spectral_class_mapping():
    assert spectral_class_from_temperature(35000) == "O"
    assert spectral_class_from_temperature(12000) == "B"
    assert spectral_class_from_temperature(8000) == "A"
    assert spectral_class_from_temperature(6500) == "F"
    assert spectral_class_from_temperature(5500) == "G"
    assert spectral_class_from_temperature(4500) == "K"
    assert spectral_class_from_temperature(3000) == "M"


def test_absolute_magnitude_formula():
    apparent = pd.Series([10.0])
    parallax = pd.Series([10.0])
    result = absolute_magnitude_from_parallax(apparent, parallax).iloc[0]
    assert math.isclose(result, 5.0)


def test_prepare_dataframe_adds_fields():
    df = pd.DataFrame({
        "source_id": [1],
        "ra": [10.0],
        "dec": [20.0],
        "parallax": [10.0],
        "parallax_error": [0.5],
        "parallax_over_error": [20.0],
        "phot_g_mean_mag": [10.0],
        "bp_rp": [0.7],
        "bp_g": [0.3],
        "g_rp": [0.4],
        "teff_gspphot": [5500.0],
        "logg_gspphot": [4.5],
        "mh_gspphot": [-0.1],
    })
    out = prepare_gaia_dataframe(df)
    assert "absolute_g_mag" in out.columns
    assert "spectral_class" in out.columns
    assert out.loc[0, "spectral_class"] == "G"
