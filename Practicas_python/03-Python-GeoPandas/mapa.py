import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt

datos = {
    "colonia": ["Terrazas del Valle", "El mariano", "Lomas del Valle", "Villa Fontana", "Zona Rio"],
    "poblacion": [30000, 25000, 50000, 5000, 10000],
    "longitud": [-116.86, -116.92, -116.88, -116.84, -117.01],
    "latitud": [32.44, 32.49, 32.46, 32.48, 32.52]
}

df = pd.DataFrame(datos)

print(df)

geometry = gpd.points_from_xy(df["longitud"], df["latitud"])

print(geometry)

gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326")

print(gdf)

gdf.to_file("colonias.geojson", driver="GeoJSON")
print("Archivo guardado: colonias.geojson")

capa = gpd.read_file("colonias.geojson")
print(capa)

capa.plot()
plt.show()