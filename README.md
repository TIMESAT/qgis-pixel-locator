# QGIS Pixel Locator

A simple **PyQGIS script** that converts map coordinates (or latitude/longitude)
to **pixel indices (column/row)** inside a GeoTIFF raster layer.

## 🧩 Features
- Works directly in the **QGIS Python Console**
- Supports any raster CRS (e.g., UTM, EPSG:32631)
- Handles both north-up and rotated rasters (via GDAL affine transform)
- Prints `col` and `row` indices for any map coordinate

## 🚀 Usage

1. Load your GeoTIFF in QGIS.
2. Select the raster layer in the **Layers panel**.
3. Open the **Python Console** (`Plugins → Python Console`).
4. Paste the following snippet:

```python
from osgeo import gdal
import numpy as np
layer = iface.activeLayer()
src = layer.dataProvider().dataSourceUri().split('|')[0]
ds = gdal.Open(src)
gt = ds.GetGeoTransform()
X, Y = 619135, 5676316  # Replace with your map coordinates
A = np.array([[gt[1], gt[2]], [gt[4], gt[5]]], float)
b = np.array([X - gt[0], Y - gt[3]], float)
col, row = np.floor(np.linalg.solve(A, b))
print(f"Column (X): {int(col)}")
print(f"Row    (Y): {int(row)}")
