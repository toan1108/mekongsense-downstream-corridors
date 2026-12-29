# Mekong Sense — Downstream River Corridors Satellite Dataset

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25714325.svg)](https://doi.org/10.5281/zenodo.25714325)
[![Version 1.0.0 DOI](https://img.shields.io/badge/v1.0.0_DOI-10.5281%2Fzenodo.25714326-blue)](https://doi.org/10.5281/zenodo.25714326)
[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC_BY--NC_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc/4.0/)

Analysis-ready, multi-sensor **public satellite observations** for **81 river corridors downstream of major reservoirs** across Vietnam, Laos, Cambodia, and China.

- **Download the full dataset (`release_v1.0.zip`, 66.56 MB, 970 files) on Zenodo:**
  - Latest version (Concept DOI): <https://doi.org/10.5281/zenodo.25714325>
  - Version `1.0.0` (exact archive): <https://doi.org/10.5281/zenodo.25714326>
- **Authors:**
  - **Duc Toan Pham** — ORCID: [`0009-0002-6085-4246`](https://orcid.org/0009-0002-6085-4246)
  - **Tam Tran** — ORCID: [`0009-0004-3363-6192`](https://orcid.org/0009-0004-3363-6192)
- **Standards:** `EPSG:4326` (WGS84) · `EGM2008` orthometric height (m) · `ISO-8601 UTC`

> This GitHub repository holds **documentation, the reach catalog, citation metadata, and example scripts only**. The full archive (`release_v1.0.zip`) is hosted permanently on Zenodo so all downloads and citations stay under a single DOI.

---

## Dataset Summary (`v1.0.0`)

| Component | Count | Rows / Format | Source |
| :--- | :---: | :--- | :--- |
| Corridor polygons | `81` | GeoJSON (`EPSG:4326`) | HydroSHEDS / OSM / SRTM-derived |
| River widths | `81` | `183,455` rows (Parquet) | Sentinel-1 IW GRD & Sentinel-2 MSI |
| Water surface elevations (SWOT) | `81` | `550,128` rows (Parquet) | NASA/CNES SWOT L2 HR (`RiverSP_Node` & `PIXC`) |
| Water surface elevations (ICESat-2) | `48` | `893` rows (CSV) | NASA NSIDC ICESat-2 `ATL13` |
| 10 m flood masks | `593` | Single-band `uint8` GeoTIFF | Sentinel-1 (`0` dry, `1` water, `255` NoData) |

Reach tiers in [`catalog_v1.0.csv`](./catalog_v1.0.csv):
- **`GOLD_15`** (`15` reaches): dense flood-mask stacks (`11–26` GeoTIFFs/reach) across 5 major basins.
- **`STANDARD`** (`60` reaches): clean multi-sensor observations (`3–5` GeoTIFFs/reach).
- **`STANDARD_QA_ADVISORY`** (`6` reaches): steep canyon or sparse-SWOT reaches included with explicit notes in `qa_note`.

Every record is processed from public satellite archives with **zero synthetic observations** (`is_synthetic = False`) and **zero proprietary ground-station data**.

---

## Known Limitations

- `d_x_area_m2` in SWOT Parquet files is `100%` `NaN` because the upstream Hydrocron API returned `no_data` sentinels for this domain; the column is kept for schema stability.
- `slope_m_m` in SWOT Parquet files is `1.62%` `NaN` where parent reach slope was unavailable.
- `width_m = 0` appears in `0.49%` of Sentinel-1/2 rows (`902 / 183,455`), mainly Sentinel-2 bins over narrow, shaded mountain streams.
- Four small streams without SWOT data (`hoa_son_main`, `song_khan_main`, `suoi_da_main`, `vinh_son_c_main`) are excluded from `v1.0`.

See [`DATA_DICTIONARY.md`](./DATA_DICTIONARY.md) for full column definitions and schemas.

---

## Quick Start (Python)

After downloading and extracting `release_v1.0.zip` from [Zenodo](https://doi.org/10.5281/zenodo.25714326):

```python
from pathlib import Path
import geopandas as gpd
import pandas as pd

root = Path("release_v1.0")
catalog = pd.read_csv(root / "catalog_v1.0.csv")
print(catalog["tier"].value_counts())

rid = "buon_kuop_main"
poly = gpd.read_file(root / f"spatial_masks/{rid}_corridor_polygon.geojson")
sar = pd.read_parquet(root / f"spatial_corridors/corridor_sar_width_{rid}.parquet")
swot = pd.read_parquet(root / f"spatial_corridors/downstream_swot_nodes_{rid}.parquet")

print(f"{rid}: {len(sar)} SAR/S2 width rows, {len(swot)} SWOT rows, area={poly.area.sum():.6f} deg^2")
```

A runnable copy is available at [`examples/quickstart.py`](./examples/quickstart.py).

---

## License & Commercial Use

Licensed under **[Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)](https://creativecommons.org/licenses/by-nc/4.0/)**:
- **Free** for academic research, teaching, and non-commercial community applications with attribution.
- **Commercial use** requires explicit permission from the authors — please open a GitHub Issue to get in touch.

---

## Citation

If you use this dataset, please cite it using [`CITATION.cff`](./CITATION.cff) or:

> Pham, D. T., & Tran, T. (2026). *Satellite Observations of River Corridors Downstream of Major Reservoirs in Vietnam and the Mekong Basin* (Version 1.0.0) [Data set]. Zenodo. <https://doi.org/10.5281/zenodo.25714326>

---

## Issues, Requests & Optional Support

- Found an issue or want to suggest additional river corridors for `v2.0`? Open a **GitHub Issue**.
- This dataset is released free for research and education. If it saves you time and you would like to help cover hosting/processing costs (completely optional), you can configure or use the **Sponsor** button on this repository once enabled.
