# Select the target raster layer:
# EITHER rely on the active layer...
layer = iface.activeLayer()
# ...OR explicitly by name:
# from qgis.core import QgsProject
# layer = QgsProject.instance().mapLayersByName("your_layer_name")[0]

if layer is None or layer.type() != layer.RasterLayer:
    raise Exception("Select a raster layer in the Layers panel (GeoTIFF).")

# Your map coordinates in the layer CRS (EPSG:32631)
x, y = 619135, 5676316

# Pixel size and extent
px = layer.rasterUnitsPerPixelX()
py = layer.rasterUnitsPerPixelY()
ext = layer.extent()

# Origin for north-up rasters: top-left corner (x_min, y_max)
col = int((x - ext.xMinimum()) / px)
row = int((ext.yMaximum() - y) / py)

w, h = layer.width(), layer.height()
in_bounds = (0 <= col < w) and (0 <= row < h)

print(f"Column (X): {col}")
print(f"Row    (Y): {row}")
print(f"In raster bounds: {in_bounds}  (width={w}, height={h})")
