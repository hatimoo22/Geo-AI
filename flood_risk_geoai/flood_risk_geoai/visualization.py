import folium
from shapely.geometry import mapping

def flood_map(flood_gdf, save_path="flood_map.html"):
    m = folium.Map(location=[0,0], zoom_start=3, tiles="OpenStreetMap")

    for _,row in flood_gdf.iterrows():
        folium.GeoJson(mapping(row.geometry), 
                       style_function=lambda x: {"color": "blue", "weight":1, "fillOpacity":0.4}
                      ).add_to(m)

    m.save(save_path)
    return save_path
