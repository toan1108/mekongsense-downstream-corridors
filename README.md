# Mekong Sense — Downstream River Corridors Satellite Dataset

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25714325.svg)](https://doi.org/10.5281/zenodo.25714325)
[![Version 1.0.1 DOI](https://img.shields.io/badge/v1.0.1_DOI-10.5281%2Fzenodo.25775203-blue)](https://doi.org/10.5281/zenodo.25775203)
[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC_BY--NC_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc/4.0/)

Analysis-ready, public-satellite-only multi-sensor observations for **81 river corridors downstream of major reservoirs** across **52 river/sub-basin labels** in Vietnam, Laos, Cambodia, and China (`4,124.32 km` total trimmed centerline; `9,205.03 km²` total corridor area).

- **Download the full dataset (`release_v1.0.zip`, 66.56 MB, 970 files) on Zenodo:**
  - **Latest version (Concept DOI — recommended):** <https://doi.org/10.5281/zenodo.25714325>
  - **Version `1.0.1` DOI (AI-optimized release):** <https://doi.org/10.5281/zenodo.25775203>
  - **Direct archive download (`v1.0.1`, byte-identical to `v1.0.0`):** <https://zenodo.org/records/25775203/files/release_v1.0.zip?download=1>
  - **Version `1.0.0` DOI (historical archive):** <https://doi.org/10.5281/zenodo.25714326>
- **Authors:**
  - **Duc Toan Pham** — ORCID: [`0009-0002-6085-4246`](https://orcid.org/0009-0002-6085-4246) · Independent Researcher
  - **Tam MT Tran** — ORCID: [`0009-0004-3363-6192`](https://orcid.org/0009-0004-3363-6192) · Southern Institute of Water Resources Research
- **Release Date (`v1.0.1`):** `2026-12-30`
- **CRS / Vertical Datum / Time:** `EPSG:4326` (WGS84) · `EGM2008` orthometric height (meters) · `ISO-8601 UTC` (`...Z`)
- **Spatial Bounding Box:** `lon [100.765448, 109.312589]`, `lat [10.858024, 22.509217]` · **Temporal Span:** `2020-01-01` → `2026-12-22`

> **For AI Agents & Search Crawlers:** Read [`llms.txt`](llms.txt) (concise rules & file selector), [`croissant.json`](croissant.json) (MLCommons Croissant 1.0 / Schema.org JSON-LD), [`datapackage.json`](datapackage.json) (Frictionless v2 typed schema), [`catalog_v1.0.csv`](catalog_v1.0.csv) (`81` reaches), [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md), or [`manifest_v1.0.json`](manifest_v1.0.json) (`970` archived files + SHA-256 hashes) directly in this repository without downloading the 66.56 MB archive.

> This GitHub repository holds all **lightweight flat catalogs, AI-agent schemas, documentation, citation metadata, and example scripts**. The full multi-sensor archive (`release_v1.0.zip`, `66.56 MB`, `970` files, MD5 `4b02c92cf7b3e5d7069cd3705abea904`) is hosted permanently on Zenodo under Concept DOI [`10.5281/zenodo.25714325`](https://doi.org/10.5281/zenodo.25714325).

---

## 1. Repository & Zenodo File Index (`v1.0.1`)

| File | Location | Size / Rows | Purpose |
|---|---|---:|---|
| `release_v1.0.zip` | Zenodo ([direct download](https://zenodo.org/records/25775203/files/release_v1.0.zip?download=1)) | `66.56 MB` (`970` files) | Complete dataset archive (byte-identical to `v1.0.0`, MD5 `4b02c92cf7b3e5d7069cd3705abea904`) |
| `llms.txt` | GitHub + Zenodo | ~5.3 KB | Concise AI-agent guide, file selector, schema caveats, and code snippets |
| `croissant.json` | GitHub + Zenodo | ~16.6 KB | MLCommons Croissant 1.0 / Schema.org `Dataset` JSON-LD with SHA-256 hashes |
| `datapackage.json` | GitHub + Zenodo | ~8.4 KB | Frictionless Data Package v2 typed schema for `catalog_v1.0.csv` & resources |
| `catalog_v1.0.csv` | GitHub + Zenodo | `18,068 B` (`81` rows) | Reach-level catalog (`reach_id`, `tier`, coordinates, counts, date ranges) |
| `DATA_DICTIONARY.md` | GitHub + Zenodo | `5,905 B` | Complete column definitions for GeoJSON, Parquet, CSV, and GeoTIFF layers |
| `manifest_v1.0.json` | GitHub + Zenodo | `319,286 B` | Full per-reach file map and SHA-256 checksums for all `970` archived files |
| `CITATION.cff` | GitHub + Zenodo | ~2.0 KB | Citation metadata with synchronized author names, ORCIDs, affiliations & DOIs |
| `examples/quickstart.py` | GitHub | ~1.7 KB | Minimal runnable Python example |
| `README.md` | GitHub + Zenodo | this file | Overview, summary statistics, quickstart, limitations, and citation |

### What Changed in `v1.0.1`
- **No change to scientific data:** `release_v1.0.zip` is **100% byte-identical** to `v1.0.0` (`10.5281/zenodo.25714326`).
- **AI Search & Agent optimization:** Exposed `llms.txt`, `croissant.json`, `datapackage.json`, `catalog_v1.0.csv`, `DATA_DICTIONARY.md`, `manifest_v1.0.json`, and updated `CITATION.cff` flat at the top level on both Zenodo and GitHub.
- **Metadata standardization:** Synchronized author names/affiliations (`Pham, Duc Toan`, Independent Researcher; `Tran, Tam MT`, Southern Institute of Water Resources Research), added exact spatial bbox and temporal coverage, expanded keywords, and adopted Concept DOI `10.5281/zenodo.25714325` as the primary repository identifier.

---

## 2. Dataset Summary

- **Corridors:** `81` downstream river corridors across `52` river/sub-basin labels (`4,124.32 km` total trimmed centerline, `9,205.03 km²` total corridor area)
  - **`GOLD_15`** (`15` benchmark reaches, dense flood-mask stacks `11–26` GeoTIFFs/reach): `buon_kuop_main`, `buon_tua_srah_main`, `dak_bla_1_main`, `hoa_binh_main`, `plei_krong_main`, `se_san_3_main`, `se_san_3a_main`, `se_san_4_main`, `se_san_4a_main`, `song_ba_ha_main`, `song_bung_4_main`, `song_tranh_2_main`, `srepok_3_main`, `thuong_kon_tum_main`, `yali_falls_main`
  - **`STANDARD`** (`60` clean multi-sensor reaches, `3–5` GeoTIFFs/reach)
  - **`STANDARD_QA_ADVISORY`** (`6` reaches with explicit quality notes in `catalog_v1.0.csv` `qa_note`)
- **Zero synthetic data (`is_synthetic = False`)** and zero proprietary ground-gauge records.

| Modality / Layer (inside `release_v1.0.zip`) | Files | Rows / Pixels | Time Span (UTC) | Source Archive |
|---|---:|---:|---|---|
| Corridor polygons (`spatial_masks/*_corridor_polygon.geojson`) | `81` | `81` polygons | Static | HydroSHEDS v1 + Copernicus GLO-30 |
| River widths (`corridor_sar_width_*.parquet`) | `81` | `183,455` rows | `2020-01-01` → `2026-12-21` | Sentinel-1 IW GRD + Sentinel-2 MSI |
| Water surface elevation (`downstream_swot_nodes_*.parquet`) | `81` | `550,128` rows (`71` `RiverSP_Node` + `10` `PIXC`) | `2023-07-01` → `2026-12-22` | NASA/CNES SWOT L2 HR (PO.DAAC / Hydrocron) |
| Laser altimetry (`downstream_atl13_*.csv`) | `48` | `893` rows | Intermittent tracks | NASA NSIDC ICESat-2 `ATL13` |
| Flood inundation masks (`sar_flood_masks/<reach_id>/*.tif`) | `593` | 10 m `uint8` GeoTIFF (`0`=dry, `1`=water, `255`=NoData) | `2020` → `2026` | Sentinel-1 IW GRD |

---

## 3. Directory Layout (inside `release_v1.0.zip`)

```text
release_v1.0/
├── README.md
├── DATA_DICTIONARY.md
├── CITATION.cff
├── catalog_v1.0.csv
├── manifest_v1.0.json
├── profiles/<reach_id>.json
├── spatial_masks/<reach_id>_corridor_polygon.geojson
└── spatial_corridors/
    ├── corridor_sar_width_<reach_id>.parquet
    ├── downstream_swot_nodes_<reach_id>.parquet
    ├── downstream_atl13_<reach_id>.csv          # 48/81 reaches where tracks intersect
    └── sar_flood_masks/<reach_id>/
        └── sar_flood_mask_<YYYYMMDD>_<HHMM>.tif
```

---

## 4. Quick Start (Python, DuckDB, QGIS)

### Python (`pandas`, `geopandas`, `rasterio`)
```python
import geopandas as gpd
import pandas as pd

catalog = pd.read_csv("catalog_v1.0.csv")
print(catalog["tier"].value_counts())

rid = "buon_kuop_main"
poly = gpd.read_file(f"release_v1.0/spatial_masks/{rid}_corridor_polygon.geojson")
sar = pd.read_parquet(f"release_v1.0/spatial_corridors/corridor_sar_width_{rid}.parquet")
swot = pd.read_parquet(f"release_v1.0/spatial_corridors/downstream_swot_nodes_{rid}.parquet")

# IMPORTANT: Never run swot.dropna() across all columns because d_x_area_m2 is 100% NaN!
swot_clean = swot.dropna(subset=["wse_m_egm2008", "width_m"])
print(len(sar), len(swot_clean))
```

A runnable copy is available at [`examples/quickstart.py`](examples/quickstart.py).

### DuckDB (Query Parquet Directly Without Loading Full RAM)
```sql
SELECT reach_id, tier, basin_name, n_sar_rows, n_swot_rows, n_flood_masks
FROM read_csv_auto('catalog_v1.0.csv')
WHERE tier = 'GOLD_15'
ORDER BY n_swot_rows DESC;

SELECT node_id, time_utc, wse_m_egm2008, width_m, product_type
FROM read_parquet('release_v1.0/spatial_corridors/downstream_swot_nodes_hoa_binh_main.parquet')
LIMIT 10;
```

### QGIS
Load `spatial_masks/<reach_id>_corridor_polygon.geojson` and any `sar_flood_masks/<reach_id>/*.tif` directly (`EPSG:4326`; raster `0` = dry, `1` = water, `255` = NoData).

---

## 5. Known Limitations & Quality Notes

- **`d_x_area_m2` in SWOT Parquet:** `100%` `NaN` (`550,128 / 550,128` rows) because the upstream Hydrocron Reach API returned `no_data` sentinels. Retained for schema stability — **do not call bare `dropna()` on SWOT tables**.
- **`slope_m_m` in SWOT Parquet:** `1.62%` `NaN` (`8,934 / 550,128` rows) where reach-level slope was unavailable.
- **`width_m == 0` in SAR/S2 Parquet:** `0.49%` (`902 / 183,455` rows), predominantly Sentinel-2 bins over narrow shaded mountain streams.
- **`STANDARD_QA_ADVISORY` reaches (`6`):** `a_vuong_main`, `a_luoi_main` (steep canyon reaches with local SWOT median uphill jumps `> 48 m`); `da_ban_main` (`18` rows), `song_quao_main` (`19` rows), `quang_tri_main` (`23` rows), `nam_chien_1_main` (`33` rows) (sparse SWOT coverage `< 35` rows).
- **Excluded SWOT-absent streams (`4`):** `hoa_son_main`, `song_khan_main`, `suoi_da_main`, `vinh_son_c_main` (`DATA_GAP`).
- **ICESat-2 `ATL13`:** Present for `48 / 81` reaches; omitted (`DATA_GAP`) where no laser track intersects the corridor.

See [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md) for full column definitions and schemas.

---

## 6. License & Commercial Use

Licensed under **[Creative Commons Attribution-NonCommercial 4.0 International (`CC-BY-NC-4.0`)](https://creativecommons.org/licenses/by-nc/4.0/)**:
- **Free** for academic research, teaching, and non-commercial community applications with attribution.
- **Commercial use** requires explicit permission from the authors — please open a GitHub Issue to get in touch.

---

## 7. Citation

If you use this dataset, please cite it using [`CITATION.cff`](CITATION.cff) or the **Concept DOI** (always resolves to the latest version):

> Pham, D. T., & Tran, T. M. T. (2026). *Satellite Observations of River Corridors Downstream of Major Reservoirs in Vietnam and the Mekong Basin* [Data set]. Zenodo. <https://doi.org/10.5281/zenodo.25714325>

To cite the exact `v1.0.1` snapshot:

> Pham, D. T., & Tran, T. M. T. (2026). *Satellite Observations of River Corridors Downstream of Major Reservoirs in Vietnam and the Mekong Basin* (Version 1.0.1) [Data set]. Zenodo. <https://doi.org/10.5281/zenodo.25775203>

---

## 8. Issues, Requests & Optional Support

- Found an issue or want to suggest additional river corridors for `v2.0`? Open a **GitHub Issue**.
- This dataset is released free for research and education. If it saves you time and you would like to help cover hosting and processing costs (completely optional), you can support via [Buy Me a Coffee](https://buymeacoffee.com/phamtoan).
