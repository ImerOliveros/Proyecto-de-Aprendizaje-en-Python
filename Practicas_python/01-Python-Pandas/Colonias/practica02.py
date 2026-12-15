# Importamos Pandas y le ponemos el apodo pd.
# Pandas sirve para trabajar con tablas, como un Excel en Python.
import pandas as pd

# 1. Listas con los datos de práctica.
# Todas deben tener la misma cantidad de elementos y el mismo orden:
# la posición 0 es Terraza del Valle en todas las listas,
# la posición 1 es Lomas del Valle, y así con las demás.
colonia = ["Terraza del Valle", "Lomas del Valle", "Mariano Matamoros", "Villa Fontana", "Zona Rio", "Zona Centro"]
delegacion = ["La presa Este", "La presa Este", "La presa Este", "La presa", "Centro", "Centro"]
poblacion = [30000, 25000, 20000, 15000, 100000, 50000]
area_km2 = [5.5, 4.2, 3.8, 2.5, 10.0, 7.5]

# 2. Calculamos la densidad de cada colonia: población / área.
# range(len(poblacion)) recorre las posiciones 0, 1, 2, 3, 4 y 5.
# En cada vuelta, i es una posición y se divide
# poblacion[i] entre area_km2[i].
# El resultado queda guardado como una lista llamada densidad.
densidad = [poblacion[i] / area_km2[i] for i in range(len(poblacion))]

# 3. Juntamos las listas en un diccionario.
# Cada clave entre comillas será el nombre de una columna
# y cada lista serán los valores de esa columna.
datos = {
    "colonia": colonia,
    "delegacion": delegacion,
    "poblacion": poblacion,
    "area_km2": area_km2,
    "densidad": densidad
}

# 4. Convertimos el diccionario en una tabla de Pandas (DataFrame).
# columns indica el orden en que queremos ver las columnas.
df = pd.DataFrame(datos, columns=["colonia", "delegacion", "poblacion", "area_km2", "densidad"])

# 5. Mostramos la tabla completa en la terminal.
print(df)

# 6. Otra forma de calcular la densidad ya con Pandas:
# se divide la columna poblacion entre la columna area_km2,
# fila por fila, sin necesidad del ciclo de arriba.
# Ojo: esta línea guarda el resultado en la variable densidad,
# pero no cambia la columna densidad que ya está en df.
densidad = df["poblacion"] / df["area_km2"]

# 7. Guardamos la tabla como archivo CSV.
# index=False evita que Pandas agregue una columna extra
# con los números de fila 0, 1, 2, 3, 4 y 5.
df.to_csv("colonias.csv", index=False)