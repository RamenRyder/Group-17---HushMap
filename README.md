# HushMap - Vegetation Component

## Overview

This component is responsible for extracting vegetation-related geographical features for the HushMap environmental noise estimation system.

## Main Objectives

* Obtain satellite imagery for vegetation analysis.
* Process the imagery to calculate NDVI (Normalized Difference Vegetation Index).
* Calculate vegetation features within a selected geographical buffer.
* Provide numerical vegetation features for the integrated noise estimation model.

## Planned Features

* Satellite imagery loading (Sentinel-2 Level-2A surface reflectance)
* Cloud masking and median composite generation
* NDVI calculation using the red (B4) and near-infrared (B8) bands
* 100m buffer generation (with 250m and 500m for comparison during testing)
* Mean NDVI calculation
* Vegetation coverage calculation
* Feature output table (location ID + numerical values)

## Data Sources

* Sentinel-2 Level-2A surface reflectance (Harmonized), accessed through Google Earth Engine
* ESA WorldCover (optional, for tree cover percentage)

## Planned Output

| Column | Description |
| --- | --- |
| location_id | Identifier of the location |
| mean_ndvi | Mean NDVI within the buffer |
| veg_cover_pct | Percentage of buffer area classified as vegetation |

## Status

Initial development and setup.
