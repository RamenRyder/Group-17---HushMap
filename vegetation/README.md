# HushMap - Vegetation Component

Part of the HushMap noise-estimation pipeline (Group 17).
This component turns Sentinel-2 satellite imagery into vegetation features
(NDVI) around each location. These are numerical predictors for the shared
integrated noise model.

## Methodology (short)

1. **Imagery:** Sentinel-2 L2A (`COPERNICUS/S2_SR_HARMONIZED`) via Google Earth Engine.
   Median composite of Jan-Nov 2026 scenes with under 30% cloud, so clouds are removed.
2. **NDVI:** `(B8 - B4) / (B8 + B4)` (NIR minus red, divided by their sum), 10 m resolution.
3. **CRS:** exported in EPSG:32644 (WGS 84 / UTM 44N) so buffers are in metres.
4. **Buffers:** circles of 100 m (starting point), 250 m and 500 m around each location.
5. **Features per buffer:**
   - `mean_ndvi` - average NDVI of pixels in the buffer
   - `veg_coverage_pct` - % of pixels with NDVI above 0.3
   - `max_ndvi`, `std_ndvi` - optional extras

## Project structure

```
gee_export.js              Earth Engine script that exports the NDVI GeoTIFF
src/extract_features.py    Reads the GeoTIFF + locations, outputs the feature table
data/sample_locations.csv  Test locations (location_id, lat, lon)
output/                    Generated feature tables
requirements.txt
```

## How to run

1. Open https://code.earthengine.google.com, paste `gee_export.js`, click **Run**,
   then run the `colombo_ndvi` export task in the **Tasks** tab.
2. Download `colombo_ndvi.tif` from Google Drive into the `data/` folder.
   (`.tif` files are git-ignored because they are large.)
3. Install and run:

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt

python src/extract_features.py --ndvi data/colombo_ndvi.tif --locations data/sample_locations.csv --out output/vegetation_features.csv
```

## Output format

`output/vegetation_features.csv`:

| location_id | buffer_m | mean_ndvi | veg_coverage_pct | max_ndvi | std_ndvi |
|---|---|---|---|---|---|

To use the same format for the noise-dataset cities (Dhaka, Kota, etc.), change the
rectangle in `gee_export.js`, export a new GeoTIFF with the right UTM CRS, and use
that city's location CSV.

## Notes

- Sample coordinates in `data/sample_locations.csv` are approximate test points.
- NDVI threshold 0.3 is a starting value; test other thresholds and record the choice.
- Water gives negative NDVI; buildings and bare ground give values near 0.
