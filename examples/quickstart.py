"""Minimal quick-start for loading Mekong Sense Downstream River Corridors v1.0.1.

1. Download release_v1.0.zip from https://doi.org/10.5281/zenodo.25714325
   (v1.0.1 direct link: https://zenodo.org/records/25775203/files/release_v1.0.zip?download=1)
2. Extract it into this folder (or pass the path as the first CLI argument).
3. Run: python examples/quickstart.py [path/to/release_v1.0]
"""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd


def main() -> None:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("release_v1.0")
    catalog_path = root / "catalog_v1.0.csv"
    if not catalog_path.is_file():
        catalog_path = Path("catalog_v1.0.csv")

    catalog = pd.read_csv(catalog_path)
    print(f"Loaded catalog with {len(catalog)} reaches:")
    print(catalog["tier"].value_counts().to_string())

    rid = "buon_kuop_main"
    sar_path = root / "spatial_corridors" / f"corridor_sar_width_{rid}.parquet"
    swot_path = root / "spatial_corridors" / f"downstream_swot_nodes_{rid}.parquet"
    if sar_path.is_file() and swot_path.is_file():
        sar = pd.read_parquet(sar_path)
        swot = pd.read_parquet(swot_path)
        # IMPORTANT: Do NOT call bare swot.dropna() because d_x_area_m2 is 100% NaN.
        swot_valid = swot.dropna(subset=["wse_m_egm2008", "width_m"])
        print(f"\n{rid}: {len(sar):,} SAR/S2 width rows, {len(swot_valid):,}/{len(swot):,} valid SWOT rows")
        print(swot_valid[["time_utc", "wse_m_egm2008", "width_m", "product_type"]].head(5).to_string(index=False))
    else:
        print(
            "\nExtract release_v1.0.zip from https://doi.org/10.5281/zenodo.25714325 "
            "(v1.0.1: https://doi.org/10.5281/zenodo.25775203) "
            "to inspect Parquet/GeoJSON/GeoTIFF files."
        )


if __name__ == "__main__":
    main()
