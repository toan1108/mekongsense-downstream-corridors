# Data Dictionary — Downstream River Corridors Satellite Dataset (v1.0)

All spatial vectors and rasters use **`EPSG:4326` (WGS84 / CRS84)**, vertical elevations use **`EGM2008` (meters)**, and timestamps use **`ISO-8601 UTC` (`...Z`)**.

---

## 1. `spatial_masks/<reach_id>_corridor_polygon.geojson`
GeoJSON `FeatureCollection` containing one valid `Polygon` representing the downstream river corridor (separated from the upstream reservoir and cut upstream of the next downstream dam wall when applicable).

| Property | Type | Unit | Description |
| :--- | :--- | :--- | :--- |
| `reach_id` | string | — | Unique corridor reach identifier (`<dam_id>_main`). |
| `dam_id` | string | — | Upstream dam identifier. |
| `downstream_dam_id` | string / null | — | Next downstream dam identifier, or `null` if free-flowing. |
| `raw_centerline_km` | float | km | Raw centerline length before offsets/cuts. |
| `trimmed_centerline_km` | float | km | Final trimmed downstream corridor centerline length. |
| `corridor_area_km2` | float | km² | Area of the corridor polygon. |
| `corridor_half_width_m` | float | m | Buffer half-width around the centerline. |
| `downstream_dam_clearance_m` | float / null | m | Minimum clearance distance to downstream dam wall (`null` if none). |
| `crs` | string | — | Always `EPSG:4326`. |

---

## 2. `spatial_corridors/corridor_sar_width_<reach_id>.parquet`
Cross-sectional river water surface widths derived from 10 m Sentinel-1 SAR and Sentinel-2 optical imagery.

| Column | Type | Unit | Description & QA Notes |
| :--- | :--- | :--- | :--- |
| `datetime_utc` | string | ISO-8601 UTC | Acquisition timestamp ending in `Z`. |
| `station_km` | float | km | Along-channel distance downstream from start of reach. |
| `lon` | float | deg | Station longitude (`EPSG:4326`). |
| `lat` | float | deg | Station latitude (`EPSG:4326`). |
| `width_m` | float | m | Effective water surface width (`>= 0.0`). **Note:** `902 / 183,455` rows (`0.49%`) equal `0.0 m`, mostly Sentinel-2 bins on narrow shaded mountain streams where no water pixel met the detection threshold. |
| `water_area_ha` | float | ha | Detected water area inside the station bin (`>= 0.0`). |
| `orbit_pass` | string | — | `ASCENDING` or `DESCENDING`. |
| `sensor` | string | — | `S1_IW_GRD` or `S2`. |
| `is_synthetic` | bool | — | Always `False`. |

---

## 3. `spatial_corridors/downstream_swot_nodes_<reach_id>.parquet`
Filtered SWOT L2 HR water surface elevation observations clipped to the corridor polygon (`layover_flag == 0`, 3-layer DEM / temporal / longitudinal outlier filtering applied).

| Column | Type | Unit | Description & QA Notes |
| :--- | :--- | :--- | :--- |
| `time_utc` | string | ISO-8601 UTC | Observation timestamp ending in `Z`. |
| `node_id` | string | — | SWORD node ID (`RiverSP_Node`) or spatial bin ID (`PIXC`). |
| `lon` | float | deg | Node longitude (`EPSG:4326`). |
| `lat` | float | deg | Node latitude (`EPSG:4326`). |
| `wse_m_egm2008` | float | m | Water surface elevation referenced to `EGM2008`. |
| `wse_u_m` | float | m | Reported SWOT WSE uncertainty (`<= 1.0 m` threshold where filtered). |
| `width_m` | float | m | SWOT-reported river width (`> 0`). |
| `d_x_area_m2` | float | m² | **Known limitation:** `100%` `NaN` (`550,128 / 550,128` rows) because the upstream Hydrocron Reach API returned `no_data` sentinels for `d_x_area`. Retained for schema compatibility. |
| `slope_m_m` | float | m/m | Parent reach water surface slope (`1.62%` `NaN` where unavailable). |
| `product_type` | string | — | `RiverSP_Node` or `PIXC`. |
| `layover_flag` | int | — | Always `0` (strictly filtered). |
| `quality_flag` | int | — | `0` (best) or `1` (suspect/acceptable after secondary filters). |
| `is_synthetic` | bool | — | Always `False`. |

---

## 4. `spatial_corridors/downstream_atl13_<reach_id>.csv`
UTF-8 CSV of ICESat-2 `ATL13` inland water surface heights intersecting the corridor. Present for `48 / 81` reaches (`DATA_GAP` where no laser track intersects).

| Column | Type | Unit | Description |
| :--- | :--- | :--- | :--- |
| `date_utc` | string | ISO-8601 UTC | Acquisition timestamp ending in `Z`. |
| `lon` | float | deg | Photon-segment longitude (`EPSG:4326`). |
| `lat` | float | deg | Photon-segment latitude (`EPSG:4326`). |
| `wse_m_egm2008` | float | m | Water surface elevation (`EGM2008`). |
| `wse_u_m` | float | m | Elevation uncertainty. |
| `n_photons` | int | count | Valid photons contributing to the segment (`>= 3`). |
| `beam_id` | string | — | ICESat-2 beam identifier (e.g., `gt1l`..`gt3r`). |
| `track_id` | int | — | Reference Ground Track (RGT) number. |
| `quality_status` | string | — | `ATL13_NOMINAL_SURFACE`. |
| `is_synthetic` | bool | — | Always `False`. |

---

## 5. `spatial_corridors/sar_flood_masks/<reach_id>/sar_flood_mask_<YYYYMMDD>_<HHMM>.tif`
Single-band `uint8` GeoTIFF rasters (~10 m nominal pixel spacing, `EPSG:4326`, `nodata = 255`).

- **Pixel values:** `0` = dry land inside corridor, `1` = open water / inundated surface, `255` = NoData / radar shadow / outside corridor polygon.
- **Required TIFF tags:** `datetime_utc`, `orbit_pass`, `sensor`.

---

## 6. `catalog_v1.0.csv`
Reach-level summary table with columns: `reach_id`, `dam_id`, `basin_name`, `tier` (`GOLD_15`, `STANDARD`, `STANDARD_QA_ADVISORY`), `qa_note`, `dam_lon`, `dam_lat`, `downstream_dam_id`, `trimmed_centerline_km`, `corridor_area_km2`, `corridor_half_width_m`, `n_sar_rows`, `n_swot_rows`, `swot_product_type`, `n_atl13_rows`, `n_flood_masks`, `sar_date_min`, `sar_date_max`, `swot_date_min`, `swot_date_max`.

---

## 7. `manifest_v1.0.json`
Machine-readable package manifest containing release metadata, summary counts, per-reach relative file paths, and per-file SHA-256 checksums and byte sizes.
