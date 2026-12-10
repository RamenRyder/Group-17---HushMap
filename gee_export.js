// Run in https://code.earthengine.google.com
// Exports a median NDVI image (Sentinel-2) for Colombo to Google Drive.
// Change the rectangle [west, south, east, north] to cover your study area.

var colombo = ee.Geometry.Rectangle([79.82, 6.85, 79.95, 7.00]);

var img = ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')
  .filterBounds(colombo)
  .filterDate('2026-01-01', '2026-12-01')
  .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 30))
  .median()
  .clip(colombo);

var ndvi = img.normalizedDifference(['B8', 'B4']).rename('NDVI');

Map.centerObject(colombo, 12);
Map.addLayer(ndvi, {min: 0, max: 0.8, palette: ['white', 'green']}, 'NDVI');

Export.image.toDrive({
  image: ndvi,
  description: 'colombo_ndvi',
  region: colombo,
  scale: 10,
  crs: 'EPSG:32644',
  maxPixels: 1e9
});
