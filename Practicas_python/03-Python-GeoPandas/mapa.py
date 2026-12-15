# Importamos Pandas para trabajar con tablas.
# "as pd" es su apodo corto: en vez de escribir pandas, escribimos pd.
import pandas as pd

# Importamos GeoPandas para trabajar con tablas que tienen mapa.
# Es como Pandas, pero con una columna de geometria.
# "as gpd" es su apodo corto.
import geopandas as gpd

# Importamos matplotlib.pyplot para dibujar el mapa en una ventana.
# "as plt" es su apodo corto.
import matplotlib.pyplot as plt

# Creamos un diccionario con los datos de practica.
# Cada llave ("colonia", "poblacion", etc.) sera una columna de la tabla.
# Cada lista trae 5 valores, uno por colonia.
# El orden importa: el primer valor de cada lista es de Terrazas del Valle,
# el segundo de El mariano, y asi con las demas.
datos = {
    "colonia": ["Terrazas del Valle", "El mariano", "Lomas del Valle", "Villa Fontana", "Zona Rio"],
    "poblacion": [30000, 25000, 50000, 5000, 10000],
    "longitud": [-116.86, -116.92, -116.88, -116.84, -117.01],
    "latitud": [32.44, 32.49, 32.46, 32.48, 32.52]
}

# Convertimos el diccionario en una tabla de Pandas (DataFrame).
# Hasta aqui todavia no hay mapa: es una tabla normal, como de Excel.
df = pd.DataFrame(datos)

# Imprimimos la tabla para verificar que se creo bien.
print(df)

# Convertimos las columnas longitud y latitud en puntos del mapa.
# points_from_xy junta cada pareja de numeros en un solo punto.
# Ojo con el orden: primero longitud (x), despues latitud (y).
# El resultado es una fila de 5 puntos, todavia separados de la tabla.
geometry = gpd.points_from_xy(df["longitud"], df["latitud"])

# Imprimimos los puntos para verlos: salen como POINT (longitud latitud).
print(geometry)

# Creamos la capa: la tabla normal mas la columna de puntos.
# geometry=geometry le dice cual es la columna que trae el mapa.
# crs="EPSG:4326" es la etiqueta que dice que las coordenadas son
# longitud y latitud del mundo, para que QGIS sepa donde ponerlas.
gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326")

# Imprimimos la capa: ya trae la columna geometry al final.
print(gdf)

# Guardamos la capa como archivo GeoJSON.
# Es parecido al to_csv de Pandas, pero guarda tabla y puntos juntos.
# Este archivo es el que despues se abre en QGIS.
gdf.to_file("colonias.geojson", driver="GeoJSON")

# Avisamos en la terminal que el archivo se guardo.
print("Archivo guardado: colonias.geojson")

# Leemos la capa de vuelta desde el archivo, para comprobar que se
# guardo bien. Es como el read_csv de Pandas, pero para capas.
capa = gpd.read_file("colonias.geojson")

# Imprimimos la capa leida: debe verse igual que gdf.
print(capa)

# Dibujamos los 5 puntos en un mapa.
# column="poblacion" pinta cada punto segun su poblacion:
# amarillo = mucha gente, morado = poca gente.
# legend=True muestra la barrita de colores.
capa.plot(column="poblacion", legend=True)

# Recorremos la tabla fila por fila para ponerle nombre a cada punto.
# iterrows() pasa lista: en cada vuelta, indice es el numero de fila
# (0, 1, 2, 3, 4) y fila es esa colonia completa.
for indice, fila in capa.iterrows():
    # Escribimos el nombre de la colonia en su punto exacto.
    # fila["colonia"] es el nombre.
    # fila.geometry.x es su longitud y fila.geometry.y su latitud.
    plt.annotate(fila["colonia"], (fila.geometry.x, fila.geometry.y))

# Ponemos el titulo arriba del mapa.
# Va fuera del for (sin sangria), porque el titulo se pone una sola vez,
# no una vez por colonia.
plt.title("Poblacion por Colonia")

# Guardamos el mapa como imagen PNG en la carpeta.
# Tambien va fuera del for: se guarda una sola vez, ya con todos
# los nombres puestos.
plt.savefig("mapa_colonias.png")

# Mostramos la ventana con el mapa.
# Va al final, despues de guardar, para que la imagen no salga vacia.
plt.show()