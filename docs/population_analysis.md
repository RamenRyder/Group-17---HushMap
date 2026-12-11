\\4. Extracts population values for each grid cell using ExactExtract.

5\. Calculates the area of each grid cell in square kilometres.

6\. Calculates population density for each grid cell.

7\. Validates missing values, duplicate Grid IDs and invalid geometries.

8\. Exports the processed population grid into GeoPackage and CSV formats.



\## 8. Validation Results



\- Total grid cells: 70,036

\- Missing values: 0

\- Duplicate Grid IDs: 0

\- Invalid geometries: 0

\- Grid population total: 2,229,460.48

\- Raster population total: 2,232,843

\- Population difference: 3,382.52 (approximately 0.15%)



The small difference between the raster population total and the sum of grid-level population values is retained and documented for transparency.



\## 9. Visualization



The population density component generates the following visualizations:



\- Population density map: `docs/images/population\_density\_map.png`

\- Population density distribution chart: `docs/images/population\_density\_distribution.png`



The distribution chart contains five categories: Zero, Low, Medium, High and Very High.



\## 10. Future Work



The prepared population density data can be integrated with noise measurement data in future HushMap analysis and model development.

