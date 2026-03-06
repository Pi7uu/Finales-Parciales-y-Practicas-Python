import json
from pathlib import Path

ruta_archivo = Path("C:\\Users\\alumnomaster3\\Documents\\Pit\\Registro_datos.json")
datos_registro = None 
print(f"Buscando archivo en: {ruta_archivo}")

# --- Proceso de Lectura ---
try:
    # Abrir el archivo en modo lectura ('r') con codificación UTF-8
    with open(ruta_archivo, 'r', encoding='UTF-8') as archivo:
        # Usar json.load() para leer el archivo y convertir el JSON a un diccionario de Python
        datos_registro = json.load(archivo)
        print("Archivo leído con éxito.")
        print("Contenido del registro (diccionario de Python):")

except json.JSONDecodeError:
    print("Error: El archivo no tiene un formato JSON válido.")
else:
    print("Error: Archivo no encontrado.")
    print(f"Verifica la ruta: {ruta_archivo}")

print(datos_registro)

# La variable 'datos_registro' ahora contiene el diccionario con los datos del JSON.
datos_registro_diccionario = json.dumps(datos_registro)
print("")

print(datos_registro_diccionario)


# Una vez levantado el python de descargas y habiendolo cargado en un diccionario
# Revisar si la llave terms está en on 
# En caso que esté en on agregar al diccionario una llave más que sea status y que quede como activo 
# En caso negativo imprimir que se le debe notificar por mail al usuario que no podrá utilizar la aplicación

if 'terms' in datos_registro and datos_registro['terms'] == 'on':
    datos_registro['status'] = 'activo'
    print("La llave 'terms' está en 'on'. Se ha agregado la clave 'status' con valor 'activo'.")
    print(datos_registro)
else:
    print("debe notificar por mail al usuario que no podrá utilizar la aplicación")
    

# El diccionario con el que trabaja para procesar los datos debe 
# Crear un nuevo diccionario que sea datos procesables
# Quitar en el nuevo diccionario las llaves passwords y terms





