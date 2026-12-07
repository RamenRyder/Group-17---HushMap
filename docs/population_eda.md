# Population Density — Exploratory Data Analysis (EDA)

## 1. Overview
This analysis examines the population distribution across Colombo District using the processed WorldPop 2025 dataset.

## 2. Dataset Information
- Study Area: Colombo District, Sri Lanka
- Data Source: WorldPop 2025
- Grid Size: 100m x 100m
- Total Grid Cells: 70,036
- CRS: EPSG:32644

## 3. Population Statistics

| Metric | Value |
|---|---:|
| Total Population | 2,229,460.48 |
| Average Population per Cell | 31.83 |
| Maximum Population per Cell | 944.21 |
| Minimum Population per Cell | 0 |
| Average Population Density | 3,208.88 people/km2 |
| Maximum Population Density | 151,936.70 people/km2 |

## 4. Population Density Distribution

| Category | Density Range (people/km2) | Grid Cells | Percentage |
|---|---:|---:|---:|
| Zero | 0 | 6,236 | 8.90% |
| Low | 0-1,000 | 22,996 | 32.83% |
| Medium | 1,000-3,000 | 17,578 | 25.10% |
| High | 3,000-6,000 | 12,347 | 17.63% |
| Very High | Above 6,000 | 10,879 | 15.53% |

## 5. Data Quality Observations
- A total of 70,036 grid cells were analysed.
- No missing values were identified in the population grid.
- No duplicate Grid IDs were identified.
- No invalid geometries were identified in the previous validation.
- Some grid cells have very small areas because of boundary clipping.
- Very small polygon areas can produce unusually high population density values.

## 6. Key Findings
- Low-density cells represent the largest category, accounting for 32.83%.
- Approximately 33.16% of cells belong to the High and Very High categories combined.
- 8.90% of cells have zero population.
- Population density varies considerably across Colombo District.

## 7. Conclusion
The EDA shows a varied population distribution across Colombo District. The processed population density data can be considered a potential spatial predictor for the HushMap project. Further analysis with noise measurement data is required to evaluate its relationship with environmental noise.

