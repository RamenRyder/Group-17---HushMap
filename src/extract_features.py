"""
HushMap - Vegetation component
Reads an NDVI GeoTIFF and a CSV of locations, and calculates vegetation
features inside circular buffers around each location.

Usage:
    python src/extract_features.py \
        --ndvi data/colombo_ndvi.tif \
        --locations data/sample_locations.csv \
        --out output/vegetation_features.csv

Locations CSV columns: location_id, lat, lon  (WGS84 latitude / longitude)

Output columns:
    location_id, buffer_m, mean_ndvi, veg_coverage_pct, max_ndvi, std_ndvi
"""
import argparse

import geopandas as gpd
import numpy as np
import pandas as pd
import rasterio
from rasterio.mask import mask


def extract(ndvi_path, locations_path, buffers, threshold):
    locs = pd.read_csv(locations_path)
    points = gpd.GeoDataFrame(
        locs,
        geometry=gpd.points_from_xy(locs["lon"], locs["lat"]),
        crs="EPSG:4326",
    )

    rows = []
    with rasterio.open(ndvi_path) as src:
        # Reproject points to the raster's metric CRS (EPSG:32644 for Colombo)
        points = points.to_crs(src.crs)
        nodata = src.nodata

        for _, p in points.iterrows():
            for r in buffers:
                circle = p.geometry.buffer(r)
                try:
                    data, _ = mask(src, [circle], crop=True, filled=False)
                except ValueError:
                    # Point/buffer is outside the raster
                    rows.append(_empty_row(p["location_id"], r))
                    continue

                arr = data[0].astype("float64")
                valid = ~np.ma.getmaskarray(data[0])
                if nodata is not None:
                    valid &= arr != nodata
                valid &= np.isfinite(arr)
                values = arr[valid]

                if values.size == 0:
                    rows.append(_empty_row(p["location_id"], r))
                    continue

                rows.append(
                    {
                        "location_id": p["location_id"],
                        "buffer_m": r,
                        "mean_ndvi": round(float(values.mean()), 4),
                        "veg_coverage_pct": round(
                            float((values > threshold).mean() * 100), 2
                        ),
                        "max_ndvi": round(float(values.max()), 4),
                        "std_ndvi": round(float(values.std()), 4),
                    }
                )
    return pd.DataFrame(rows)


def _empty_row(location_id, r):
    return {
        "location_id": location_id,
        "buffer_m": r,
        "mean_ndvi": np.nan,
        "veg_coverage_pct": np.nan,
        "max_ndvi": np.nan,
        "std_ndvi": np.nan,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ndvi", required=True, help="NDVI GeoTIFF")
    ap.add_argument("--locations", required=True, help="CSV: location_id,lat,lon")
    ap.add_argument("--out", default="output/vegetation_features.csv")
    ap.add_argument("--buffers", type=int, nargs="+", default=[100, 250, 500])
    ap.add_argument(
        "--threshold", type=float, default=0.3,
        help="NDVI above this counts as vegetation (default 0.3)",
    )
    args = ap.parse_args()

    df = extract(args.ndvi, args.locations, args.buffers, args.threshold)
    df.to_csv(args.out, index=False)
    print(df.to_string(index=False))
    print(f"\nSaved {len(df)} rows to {args.out}")


if __name__ == "__main__":
    main()
