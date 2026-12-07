# HushMap - Building Density Component

## Overview

This component is responsible for extracting building-related geographical features for the HushMap environmental noise estimation system.

It analyses building footprints within a geographical buffer around a selected location and produces numerical features that will be used by the integrated noise prediction model.

## Main Objectives

- Load OpenStreetMap (OSM) building footprint data.
- Validate building geometries.
- Analyse building footprints around a selected geographical location.
- Calculate building count, building footprint coverage, and building density.
- Provide numerical building features for the integrated noise prediction model.

## Inputs

| Input | Description | Format |
|---|---|---|
| Building footprint dataset | Colombo building polygons from OpenStreetMap | GeoPackage (.gpkg) |
| Selected location | Geographic coordinates of the selected location | Latitude and longitude |

### Configuration

- **Buffer radius:** 100 metres.
- **Coordinate Reference System:** EPSG:32644 (WGS 84 / UTM Zone 44N).

The buffer radius is currently set to 100 metres and may be adjusted following team discussions and testing.

## Processing Workflow

1. Load the building footprint dataset.
2. Validate building geometries.
3. Convert the selected location into the projected coordinate reference system (EPSG:32644).
4. Generate a 100-metre-radius buffer around the selected location.
5. Identify building footprints intersecting the buffer.
6. Clip building footprints to the buffer boundary.
7. Calculate the building-related geographical features.

## Outputs

The component produces three numerical features:

| Output | Description | Unit |
|---|---|---|
| Building Count | Number of building footprints intersecting the buffer | Buildings |
| Building Coverage | Percentage of the buffer area covered by building footprints | Percentage (%) |
| Building Density | Number of buildings per square kilometre | Buildings/km² |

### Calculation Methods

- **Building Count:** Number of building footprints intersecting the buffer.
- **Building Coverage:** Total building footprint area inside the buffer divided by the buffer area, multiplied by 100.
- **Building Density:** Building count divided by the buffer area in square kilometres.

## Integration with HushMap

The three numerical outputs will be supplied to the integrated noise prediction model alongside the features produced by the other components:

- Road Proximity
- Vegetation Cover
- Population Density

The Building Density component is responsible only for extracting building-related features. It does not independently predict the environmental noise score.

## Development Status

**Completed:**
- Initial project setup and directory structure.
- Loaded Colombo building footprint dataset containing 236,818 records.
- Validated building geometries (no missing, empty, or invalid geometries detected).
- Converted building data to EPSG:32644.
- Successfully tested 100-metre buffer generation.
- Successfully calculated building count, building coverage, and building density for an initial test location.

**Next Steps:**
- Test calculations across multiple geographical locations.
- Develop a reusable building density calculation function.
- Integrate the component into the main HushMap application.
- Prepare the component outputs for integration with the noise prediction model.
