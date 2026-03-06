import math

#Ejercicio 9 

longitud1 = float(input("Ingrese Logintud 1: "))
latitud1 = float(input("Ingrese Latitud 1:"))
longitud2 = float(input("Ingrese Logintud 2: "))
latitud2 = float(input("Ingrese Latitud 2:"))

longitud1_radianes = math.radians(longitud1)
latitud1_radianes = math.radians(latitud1)  
latitud2_radianes = math.radians(latitud2) 
longitud2_radianes = math.radians(longitud2)

resultado = 6371.01 * math.acos(
    math.sin(latitud1_radianes) * math.sin(latitud2_radianes) + math.cos(latitud1_radianes) * math.cos(latitud2_radianes) * math.cos(longitud1_radianes - longitud2_radianes)
)

print(resultado)