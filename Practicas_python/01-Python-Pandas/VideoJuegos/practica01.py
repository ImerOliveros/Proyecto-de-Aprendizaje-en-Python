# Importamos Pandas y le ponemos el apodo pd.
# Pandas sirve para trabajar con tablas, como un Excel en Python.
import pandas as pd

# Título que se muestra en la terminal al correr el programa.
print("VideoJuegos")

# 1. Listas con los datos de cada videojuego.
# Todas deben tener la misma cantidad de elementos y el mismo orden:
# la posición 0 es The Witcher 3 en todas las listas,
# la posición 1 es Celeste, y así con los demás.
titulo = ["The Witcher 3: Wild Hunt", "Celeste", "Call of Duty:Modern Warfare II", "Minecraft", "Forza Horizon", "Beat Saber", "Resident Evil 4 (Remake)", "Civilization VI", "Street Fighter 6", "The Legend of Zelda: Tears of the Kingdom"]
genero = ["RPG", "Plataforma", "Shooter", "Sandbox", "Carreras", "Ritmo/Música", "Horror", "Estrategia", "Lucha", "Acción-Aventura"]
año = [2015, 2018, 2022, 2011, 2021, 2018, 2023, 2016, 2023, 2023]
plataforma_principal = ["PC/Consolas", "PC/Consolas", "PC/Consolas", "Multiplataforma", "Xbox/PC", "VR", "PC/Consolas", "PC", "PC/Consolas", "Nintendo Switch"]

# 2. Juntamos las listas en un diccionario.
# Cada clave entre comillas será el nombre de una columna
# y cada lista serán los valores de esa columna.
datos = {
    "titulo": titulo,
    "genero": genero,
    "año": año,
    "plataforma_principal": plataforma_principal
}

# 3. Mostramos el diccionario tal cual, sin formato de tabla.
# Sirve para comprobar que los datos quedaron guardados.
print(datos)

# 4. Convertimos el diccionario en una tabla de Pandas (DataFrame).
# columns indica el orden en que queremos ver las columnas.
df = pd.DataFrame(datos, columns=["titulo", "genero", "año", "plataforma_principal"])

# 5. Mostramos la tabla completa, ya acomodada en filas y columnas.
print(df)

# 6. Guardamos la tabla como archivo CSV.
# index=False evita que Pandas agregue una columna extra
# con los números de fila 0, 1, 2, etc.
df.to_csv("videojuegos.csv", index=False)

# 7. Filtramos la tabla para quedarnos solo con los juegos de 2023.
# df["año"] == 2023 revisa cada fila y da True o False.
# El df[...] de afuera se queda solo con las filas True.
# En este caso salen Resident Evil 4 (Remake),
# Street Fighter 6 y The Legend of Zelda: Tears of the Kingdom.
print(df[df["año"] == 2023])