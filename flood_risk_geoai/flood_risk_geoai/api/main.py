from fastapi import FastAPI, UploadFile
from ..model import WaterDetectionModel
from ..inference import load_sentinel6, infer_water
from ..geoprocess import mask_to_polygons
from ..visualization import flood_map
import rasterio
import tempfile

app = FastAPI(title="Flood Risk GeoAI API")

model = None

@app.on_event("startup")
def load_model():
    global model
    model = WaterDetectionModel(repo_id="your/repo")

@app.post("/predict-flood")
async def predict_flood(image: UploadFile):
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(await image.read())
        tmp_path = tmp.name

    arr, profile = load_sentinel6(tmp_path)
    mask = infer_water(model, arr)
    flood_gdf = mask_to_polygons(mask, profile)
    return {"flood_polygons": flood_gdf.to_json()}

@app.post("/visualize")
async def visualize(image: UploadFile):
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(await image.read())
        tmp_path = tmp.name

    arr, profile = load_sentinel6(tmp_path)
    mask = infer_water(model, arr)
    flood_gdf = mask_to_polygons(mask, profile)
    out = flood_map(flood_gdf)
    return {"map": out}
