import torch
import rasterio
import numpy as np

def load_sentinel6(path):
    with rasterio.open(path) as src:
        arr = src.read()
        profile = src.profile
    return arr.astype(np.float32), profile

def infer_water(model, arr, threshold=0.5):
    tensor = torch.from_numpy(arr).unsqueeze(0)  # (1,6,H,W)
    logits = model.predict(tensor)[0,0]
    mask = (logits.cpu().numpy() > threshold).astype(np.uint8)
    return mask
