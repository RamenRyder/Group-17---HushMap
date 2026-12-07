from pathlib import Path

import geopandas as gpd
import pandas as pd
import rasterio
from exactextract import exact_extract


# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data" / "population"

RASTER_PATH = DATA_DIR / "colombo_population_2025.tif"
GRID_PATH = DATA_DIR / "colombo_100m_grid.gpkg"
DISTRICT_PATH = DATA_DIR / "colombo_district.gpkg"

OUTPUT_GPKG = DATA_DIR / "colombo_population_grid.gpkg"
OUTPUT_CSV = DATA_DIR / "colombo_population_grid.csv"
SUMMARY_CSV = DATA_DIR / "colombo_population_summary.csv"


def main():

    print("Starting population density processing...")

    # Load input data
    grid = gpd.read_file(GRID_PATH)
    district = gpd.read_file(DISTRICT_PATH)

    # Read raster CRS
    with rasterio.open(RASTER_PATH) as raster:
        raster_crs = raster.crs

        raster_data = raster.read(1, masked=True)
        raster_total = float(raster_data.sum())

    # Reproject grid to raster CRS
    grid_raster_crs = grid.to_crs(raster_crs)

    # Extract population values using zonal statistics
    extracted = exact_extract(
        str(RASTER_PATH),
        grid_raster_crs,
        "sum",
        include_cols=["Grid_ID"],
        output="pandas"
    )

    # Calculate area in square kilometres
    grid["Area_km2"] = grid.geometry.area / 1_000_000

    # Add extracted population values
    population = extracted[["Grid_ID", "sum"]].rename(
        columns={"sum": "Population"}
    )

    result = grid.merge(population, on="Grid_ID", how="left")

    # Calculate population density
    result["Population_Density"] = (
        result["Population"] / result["Area_km2"]
    )

    # Calculate district area and density
    district_area = district.to_crs("EPSG:32644").geometry.area.sum() / 1_000_000

    district_density = raster_total / district_area

    # Save output files
    result.to_file(OUTPUT_GPKG, driver="GPKG")

    result.drop(columns="geometry").to_csv(
        OUTPUT_CSV,
        index=False
    )

    summary = pd.DataFrame([{
        "District": "Colombo",
        "Year": 2025,
        "Total_Population": round(raster_total),
        "Area_km2": round(district_area, 2),
        "Population_Density_per_km2": round(district_density, 2)
    }])

    summary.to_csv(SUMMARY_CSV, index=False)

    # Validation
    print("\n--- Validation Results ---")
    print("Grid records:", len(result))
    print("Missing values:", result.isnull().sum().sum())
    print("Duplicate Grid IDs:", result["Grid_ID"].duplicated().sum())
    print("Invalid geometries:", (~result.geometry.is_valid).sum())
    print("Grid population total:", result["Population"].sum())
    print("Raster population total:", raster_total)
    print(
        "Population difference:",
        raster_total - result["Population"].sum()
    )

    print("\nOutput files created successfully.")


if __name__ == "__main__":
    main()