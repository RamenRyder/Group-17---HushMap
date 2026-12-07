\# Colombo District Population Density Analysis



\## 1. Overview

This work focuses on preparing population data for the HushMap project. The analysis uses the WorldPop 2025 population dataset for Colombo District, Sri Lanka.



\## 2. Data Sources

\- Population Dataset: WorldPop 2025

\- Administrative Boundary: Sri Lanka Admin Level 2

\- Study Area: Colombo District



\## 3. Data Processing

1\. Downloaded the WorldPop 2025 population raster.

2\. Selected the Colombo District administrative boundary.

3\. Clipped the population raster using the Colombo District boundary.

4\. Calculated the total population of the district.

5\. Calculated the district area in square kilometres.

6\. Created a 100m × 100m grid.

7\. Extracted population values for each grid cell.

8\. Calculated population density for each grid cell.



\## 4. Population Density Formula



Population Density = Population / Area



Unit: People per square kilometre (people/km²).



\## 5. District-Level Results



\- District: Colombo

\- Year: 2025

\- Total Population: 2,232,843

\- Area: 687.82 km²

\- Population Density: 3,246.26 people/km²



\## 6. Output Files



\- colombo\_district.gpkg

\- colombo\_population\_summary.csv

\- colombo\_100m\_grid.gpkg

\- colombo\_population\_grid.gpkg

\- colombo\_population\_grid.csv



\## 7. Data Source Attribution



Population data source: WorldPop 2025.



License: Creative Commons Attribution 4.0 International (CC BY 4.0).



DOI: 10.5258/SOTON/WP00839



\## 8. Validation



The grid contains 70,036 cells. Missing attribute values and invalid geometries were checked.



The district-level population total and grid-level population total show a difference and require further validation.

