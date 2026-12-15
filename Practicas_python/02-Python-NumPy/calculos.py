import numpy as np

# 1. Datos de práctica.
# Los tres arreglos deben ir en el mismo orden:
# posición 0 = Terrazas, 1 = El Mariano, 2 = Lomas, 3 = Villa Fontana y 4 = Zona Rio.
colonias = np.array(["Terrazas del Valle", "El Mariano", "Lomas del Valle", "Villa Fontana", "Zona Rio"])
poblacion = np.array([30000, 25000, 50000, 5000, 10000])
area = np.array([4.0, 10.0, 7.0, 2.0, 3.0])

# 2. Densidad: NumPy divide posición por posición.
# Ejemplo: 30000 / 4.0, 25000 / 10.0, etc.
densidad = poblacion / area

print("Población:", poblacion)
# np.round(densidad, 0) redondea a 0 decimales solo para mostrar.
print("La densidad es:", np.round(densidad, 0))

# 3. Resumen de la población.
print("Total:", poblacion.sum())      # Suma todas las poblaciones.
print("Promedio:", poblacion.mean())  # Saca el promedio.
print("Máximo:", poblacion.max())     # Valor más grande.
print("Mínimo:", poblacion.min())     # Valor más chico.

# 4. Porcentaje de cada colonia.
# poblacion.sum() es un solo número, el total.
# NumPy divide cada población entre ese total y multiplica por 100.
porcentaje = poblacion / poblacion.sum() * 100
# Aquí redondeamos a 2 decimales.
print("El porcentaje de población es:", np.round(porcentaje, 2))

# 5. Filtro con máscara.
# grandes guarda True o False para cada colonia,
# según tenga 10000 habitantes o más.
grandes = poblacion >= 10000
print("¿Tiene 10000 o más?:", grandes)
# poblacion[grandes] se queda solo con las posiciones True.
print("Poblaciones que cumplen:", poblacion[grandes])
# grandes.sum() cuenta los True, porque True vale 1 y False vale 0.
print("Cuántas cumplen:", grandes.sum())

# 6. Posición del máximo y del mínimo.
# argmax y argmin no dan el valor, dan la posición (0 a 4).
print("Posición mayor población:", np.argmax(poblacion))
print("Posición mayor densidad:", np.argmax(densidad))
print("Posición menor población:", np.argmin(poblacion))
# En densidad hay empate en 2500; argmin devuelve la primera posición.
print("Posición menor densidad:", np.argmin(densidad))

# 7. Nombre de la colonia usando la posición.
# colonias[2] sería "Lomas del Valle".
print("Mayor poblacion:", colonias[np.argmax(poblacion)])
print("Mayor densidad:", colonias[np.argmax(densidad)])

# 8. Ordenar la densidad.
# np.sort ordena de menor a mayor.
print("Densidad de menor a mayor:", np.round(np.sort(densidad), 0))
# [::-1] voltea el arreglo para verlo de mayor a menor.
print("Densidad de mayor a menor:", np.round(np.sort(densidad)[::-1], 0))