# Abrir la base de datos peliculas.db y conectarse usando sqlite3
# Imprimir el resultado de una consulta
# La consulta debe mostrar los campos Movie_id y Title de las peliculas que tengan rating mayor o igual a 8. 
# Ordenar por Movie_id de forma ascendente

import sqlite3
conexion = sqlite3.connect("peliculas.db")
cursor = conexion.cursor()

consulta = "SELECT Movie_id, Title FROM IMDB WHERE Rating >= 8 ORDER BY Movie_id ASC"
cursor.execute(consulta)
resultados = cursor.fetchall()
print(resultados)

