import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]

GRID_FILE = BASE_DIR / "data/population/colombo_population_grid.gpkg"
OUTPUT_DIR = BASE_DIR / "docs/images"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load population grid
gdf = gpd.read_file(GRID_FILE)

# Remove missing and negative density values
gdf = gdf.dropna(subset=["Population_Density"])
gdf = gdf[gdf["Population_Density"] >= 0]

if gdf.empty:
    raise ValueError("No valid population density data found.")

# Set colour scale using 99th percentile
vmax = gdf["Population_Density"].quantile(0.99)

# Create population density map
fig, ax = plt.subplots(figsize=(12, 10))

gdf.plot(
    column="Population_Density",
    cmap="YlOrRd",
    linewidth=0,
    ax=ax,
    legend=True,
    norm=Normalize(vmin=0, vmax=vmax if vmax > 0 else 1),
    legend_kwds={
        "label": "Population Density (people/km2)",
        "shrink": 0.7
    }
)

ax.set_title(
    "Population Density Map - Colombo District (2025)",
    fontsize=15
)

ax.set_axis_off()

plt.tight_layout()

# Save map
map_path = OUTPUT_DIR / "population_density_map.png"
plt.savefig(map_path, dpi=300, bbox_inches="tight")
plt.close()

# Calculate density category counts automatically
density = gdf["Population_Density"]

categories = [
    "Zero",
    "Low",
    "Medium",
    "High",
    "Very High"
]

counts = [
    (density == 0).sum(),
    ((density > 0) & (density <= 1000)).sum(),
    ((density > 1000) & (density <= 3000)).sum(),
    ((density > 3000) & (density <= 6000)).sum(),
    (density > 6000).sum()
]

# Create density distribution chart
fig, ax = plt.subplots(figsize=(10, 6))

ax.bar(categories, counts)

ax.set_title("Population Density Distribution - Colombo")
ax.set_xlabel("Population Density Category")
ax.set_ylabel("Number of Grid Cells")

plt.tight_layout()

# Save chart
chart_path = OUTPUT_DIR / "population_density_distribution.png"
plt.savefig(chart_path, dpi=300, bbox_inches="tight")
plt.close()

print("Visualization completed successfully!")
print("Total valid grid cells:", len(gdf))
print("Density category counts:", dict(zip(categories, counts)))
print("Map:", map_path)
print("Chart:", chart_path)