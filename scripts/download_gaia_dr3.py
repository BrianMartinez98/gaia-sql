from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


def build_query(limit: int) -> str:
    return f"""
SELECT TOP {limit}
    g.source_id,
    g.ra,
    g.dec,
    g.parallax,
    g.parallax_error,
    g.parallax_over_error,
    g.phot_g_mean_mag,
    g.bp_rp,
    g.bp_g,
    g.g_rp,
    ap.teff_gspphot,
    ap.logg_gspphot,
    ap.mh_gspphot
FROM gaiadr3.gaia_source AS g
JOIN gaiadr3.astrophysical_parameters AS ap
ON g.source_id = ap.source_id
WHERE
    g.parallax > 0
    AND g.parallax_over_error > 10
    AND g.phot_g_mean_mag IS NOT NULL
    AND g.bp_rp IS NOT NULL
    AND g.bp_g IS NOT NULL
    AND g.g_rp IS NOT NULL
    AND ap.teff_gspphot IS NOT NULL
    AND ap.logg_gspphot IS NOT NULL
    AND ap.mh_gspphot IS NOT NULL
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Download a Gaia DR3 stellar sample.")
    parser.add_argument("--limit", type=int, default=20000, help="Maximum number of rows to request.")
    parser.add_argument("--output", type=Path, default=ROOT / "data" / "raw" / "gaia_dr3_stars.csv")
    args = parser.parse_args()

    try:
        from astroquery.gaia import Gaia
    except ImportError as exc:
        raise SystemExit("astroquery is required. Install dependencies with: pip install -r requirements.txt") from exc

    args.output.parent.mkdir(parents=True, exist_ok=True)
    query = build_query(args.limit)

    print(f"Requesting up to {args.limit:,} Gaia DR3 rows...")
    job = Gaia.launch_job_async(query)
    results = job.get_results()
    df = results.to_pandas()
    df.to_csv(args.output, index=False)

    print(f"Saved raw Gaia data to: {args.output}")
    print(f"Shape: {df.shape}")
    print(df.head())


if __name__ == "__main__":
    main()
