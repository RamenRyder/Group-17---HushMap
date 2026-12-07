\# Colombo District Population Density Analysis



\## 1. Overview



This work focuses on preparing population data for the HushMap project. The analysis uses the WorldPop 2025 population dataset for Colombo District, Sri Lanka.



The main objective is to calculate population density and prepare population data for further spatial analysis and model development.



\## 2. Data Sources



\- Population Dataset: WorldPop 2025

\- Administrative Boundary: Sri Lanka Admin Level 2

\- Study Area: Colombo District



\## 3. Data Processing



1\. Downloaded the WorldPop 2025 population raster.

2\. Selected the Colombo District administrative boundary.

3\. Clipped the population raster using the Colombo District boundary.

4\. Calculated the district-level population total.

5\. Calculated the district area in square kilometres.

6\. Created a 100m × 100m grid.

7\. Extracted population values for each grid cell using zonal statistics.

8\. Calculated population density for each grid cell.

9\. Exported the processed data into GeoPackage and CSV formats.



\## 4. Population Density Formula



Population Density = Population / Area



Unit: People per square kilometre (people/km²).



\## 5. District-Level Results



\- District: Colombo

\- Year: 2025

\- Total Population: 2,232,843

\- Area: 687.82 km²

\- Population Density: 3,246.27 people/km²



\## 6. Output Files



The following files are generated for the Population Density component:



\- colombo\_district.gpkg

\- colombo\_population\_2025.tif

\- colombo\_population\_summary.csv

\- colombo\_100m\_grid.gpkg

\- colombo\_population\_grid.gpkg

\- colombo\_population\_grid.csv



\## 7. Python Implementation



The population processing workflow is implemented in:



`src/population/population\_density.py`



The Python script uses the following libraries:



\- GeoPandas: Reading and processing spatial datasets.

\- Rasterio: Reading population raster data.

\- Pandas: Managing tabular data and exporting CSV files.

\- ExactExtract: Extracting population values from raster data using grid polygons.



\### Processing Steps



1\. Loads the population raster and spatial grid.

2\. Reads the raster coordinate reference system.

3\. Reprojects the grid to match

