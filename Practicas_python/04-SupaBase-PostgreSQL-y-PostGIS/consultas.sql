-- Proyecto 4: PostgreSQL + PostGIS
-- Tabla de colonias de práctica con su punto en el mapa.
-- SQL normal guarda la lista. PostGIS pone los pines y mide distancias.
-- Ojo: este archivo es para releer lo que ya hiciste en Supabase.
-- No lo corras completo otra vez sobre la misma tabla, porque el INSERT
-- metería las 7 colonias de nuevo y quedarían duplicadas.

-- 1. Crear la tabla vacía.
-- Primero se dice qué columnas lleva y de qué tipo es cada una.
-- id serial primary key: número que se pone solo, 1, 2, 3...
-- text: palabras. integer: números enteros.
-- double precision: números con decimales, como las coordenadas.
create table colonias_practica (
  id serial primary key,
  colonia text,
  poblacion integer,
  longitud double precision,
  latitud double precision
);

-- 2. Meter las colonias.
-- insert into = mete en. Primero van las columnas, luego los valores
-- en el mismo orden. El id no va porque se pone solo.
-- En SQL los textos van con comillas simples.
-- Estas son las 7 colonias finales, ya con coordenadas de Tijuana.
insert into colonias_practica (colonia, poblacion, longitud, latitud)
values
  ('Terrazas del Valle', 30000, -116.86, 32.44),
  ('Margaritas residencial', 15000, -116.83, 32.45),
  ('Natura', 30000, -116.82, 32.43),
  ('El mariano', 25000, -116.92, 32.49),
  ('Lomas del Valle', 50000, -116.88, 32.46),
  ('Villa Fontana', 5000, -116.84, 32.48),
  ('Zona Rio', 10000, -117.01, 32.52);

-- 3. Ver toda la tabla.
-- select = tráeme. El * significa todas las columnas.
-- order by id acomoda las filas por su número.
select * from colonias_practica order by id;

-- 4. Corregir una fila.
-- update = corrige. set = ponle estos valores nuevos.
-- where id = 2 es lo más importante: solo esa fila.
-- Sin el where se cambiarían todas las filas.
-- Así corregiste Margaritas, y luego Natura con id = 3.
update colonias_practica
set longitud = -116.83, latitud = 32.45
where id = 2;

-- 5. Filtrar filas.
-- where también sirve para filtrar, como en Pandas.
-- Esto trae solo las colonias con población de 30000 o más:
-- Terrazas, Natura y Lomas del Valle.
select * from colonias_practica
where poblacion >= 30000
order by id;

-- 6. Contar y sumar.
-- count(*) cuenta las filas: 7.
-- sum(poblacion) suma la columna: 165000.
-- as le pone nombre a la respuesta, como una etiqueta.
select count(*) as total_colonias,
       sum(poblacion) as poblacion_total
from colonias_practica;

-- 7. Prender PostGIS.
-- PostGIS es el complemento de mapas de PostgreSQL.
-- if not exists significa: si ya estaba prendido, no truene.
create extension if not exists postgis;

-- 8. Agregar la columna del mapa.
-- alter table = cambia esta tabla. add column = agrega una columna.
-- geom guardará el pin de cada colonia.
-- geometry(Point, 4326): puntos, en el sistema EPSG:4326,
-- el mismo que usaste en GeoPandas.
alter table colonias_practica
add column geom geometry(Point, 4326);

-- 9. Llenar los pines.
-- ST_MakePoint(longitud, latitud) hace el punto.
-- Ojo al orden: longitud primero, latitud después.
-- ST_SetSRID(..., 4326) dice que las coordenadas son EPSG:4326.
-- Aquí no lleva where a propósito: se llenan las 7 filas.
update colonias_practica
set geom = ST_SetSRID(ST_MakePoint(longitud, latitud), 4326);

-- 10. Ver los puntos.
-- El pin se guarda en un formato interno que no se lee fácil.
-- ST_AsText lo convierte a texto: POINT(-116.86 32.44).
select id, colonia, ST_AsText(geom) as punto
from colonias_practica
order by id;

-- 11. Medir una distancia: punto A a punto B.
-- a y b son dos copias de la misma tabla.
-- a es Terrazas (id 1), tu casa. b es Zona Rio (id 7), tu destino.
-- ST_Distance es la regla que mide entre los dos pines.
-- ::geography mide sobre la Tierra de verdad y da metros,
-- por eso se divide entre 1000 para ver kilómetros: 16.66 km.
-- round(..., 2) redondea a 2 decimales.
select round((ST_Distance(a.geom::geography, b.geom::geography) / 1000)::numeric, 2) as distancia_km
from colonias_practica a, colonias_practica b
where a.id = 1 and b.id = 7;

-- 12. Las 3 colonias más cercanas a Terrazas.
-- a queda fijo en Terrazas y b va pasando por las demás colonias.
-- b.id <> 1 significa: todas menos Terrazas misma.
-- order by distancia_km acomoda de la más cercana a la más lejos.
-- limit 3 se queda con las primeras 3:
-- Lomas 2.91 km, Margaritas 3.03 km, Natura 3.92 km.
select b.colonia,
       round((ST_Distance(a.geom::geography, b.geom::geography) / 1000)::numeric, 2) as distancia_km
from colonias_practica a, colonias_practica b
where a.id = 1 and b.id <> 1
order by distancia_km
limit 3;

-- 13. Colonias dentro de un radio de 5 km.
-- ST_DWithin dibuja un círculo alrededor del punto A
-- y trae las colonias que caen dentro.
-- El 5000 va en metros: 5000 metros = 5 km.
-- Salieron Margaritas, Natura, Lomas del Valle y Villa Fontana.
select b.colonia, b.poblacion
from colonias_practica a, colonias_practica b
where a.id = 1 and b.id <> 1
  and ST_DWithin(a.geom::geography, b.geom::geography, 5000)
order by b.id;
