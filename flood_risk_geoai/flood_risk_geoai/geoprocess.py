import geopandas as gpd
import rasterio.features
from shapely.geometry import shape

def mask_to_polygons(mask, profile):
    transform = profile["transform"]
    shapes = rasterio.features.shapes(mask, transform=transform)
    polys = [shape(geom) for geom,val in shapes if val == 1]
    return gpd.GeoDataFrame(geometry=polys, crs=profile["crs"])

def compute_impacted_houses(houses_path, flood_gdf):
    houses = gpd.read_file(houses_path).to_crs(flood_gdf.crs)
    impacted = gpd.overlay(houses, flood_gdf, how="intersection")
    return impacted, len(impacted), len(houses)
