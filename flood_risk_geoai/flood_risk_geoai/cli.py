import argparse
from .model import WaterDetectionModel
from .inference import load_sentinel6, infer_water
from .geoprocess import mask_to_polygons, compute_impacted_houses
from .visualization import flood_map

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--image", required=True)
    parser.add_argument("--houses", required=True)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--output", default="flooded_houses.geojson")
    args = parser.parse_args()

    model = WaterDetectionModel(repo_id=args.repo)
    arr, profile = load_sentinel6(args.image)
    mask = infer_water(model, arr)
    flood_gdf = mask_to_polygons(mask, profile)

    impacted, n_impacted, n_total = compute_impacted_houses(args.houses, flood_gdf)
    impacted.to_file(args.output, driver="GeoJSON")

    flood_map(flood_gdf, "flood_map.html")

    print(f"Flooded houses: {n_impacted}/{n_total}")
    print("Saved:", args.output, "and flood_map.html")
