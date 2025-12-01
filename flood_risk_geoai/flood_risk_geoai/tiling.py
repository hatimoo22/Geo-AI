import numpy as np

def create_tiles(arr, tile_size=512, overlap=32):
    C,H,W = arr.shape
    tiles = []
    positions = []

    for y in range(0, H, tile_size - overlap):
        for x in range(0, W, tile_size - overlap):
            tile = arr[:, y:y+tile_size, x:x+tile_size]
            tiles.append(tile)
            positions.append((x,y))
    return tiles, positions

def stitch_tiles(tiles, positions, H, W):
    mask = np.zeros((H,W), dtype=np.uint8)

    for tile,(x,y) in zip(tiles,positions):
        h,w = tile.shape
        mask[y:y+h, x:x+w] = np.maximum(mask[y:y+h, x:x+w], tile)
    return mask
