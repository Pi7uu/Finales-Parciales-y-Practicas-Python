# Ejercicio 1. En el depósito del local de informática Almagro hay varios artículos.
# Te pasan la información del inventario en formato JSON.
# Para trabajar debes usar la biblioteca json

# Transforme a una lista y a un diccionario almacen1_json y almacen2_json

# Calcule el valor total que tiene el inventario del negocio.

# Cree un diccionario "inventario" que contenga como clave "valor_inventario:" y valor el monto total de inventario obtenido
# Transforme el diccionario inventario a formato JSON

import json


almacen1_json = '''
{"nombre": "Disco Duro SSD", "precio_unitario": 55.00, "cantidad": 50}
'''

almacen2_json = '''
[
  {"nombre": "Tarjeta Gráfica RTX", "precio_unitario": 350.00, "cantidad": 10},
  {"nombre": "Memoria RAM 16GB", "precio_unitario": 60.00, "cantidad": 25},
  {"nombre": "Monitor LED 24", "precio_unitario": 120.00, "cantidad": 15}
]
'''

#1 dicc. 2 lista
almacen1_dict = json.loads(almacen1_json)
almacen2_list = json.loads(almacen2_json)


print(f"almacen1_dict: {almacen1_dict}"  )
print(f"almacen2_list: {almacen2_list}"  )

valor_almacen1 = almacen1_dict["precio_unitario"] * almacen1_dict["cantidad"]

valor_almacen2 = sum(
    articulo["precio_unitario"] * articulo["cantidad"] 
    for articulo in almacen2_list
)

valor_total = valor_almacen1 + valor_almacen2

inventario = {
    "valor_inventario": valor_total
}
inventario_json = json.dumps(inventario, indent=4)
print(f"Valor Total del Inventario: **${valor_total}**")
print(inventario_json)

# Crear una clase producto. La misma en su constructor tiene comienza con el nombre y el stock_inicial

# El producto comienza con un atributo de clase conteo_sku que inicializa en cero y se actualiza con cada objeto
# Cada vez que se crea el producto con conteo_sku se le asigna al atributo de instancia sku_producto
# Por lo que producto tendrá 3 atributos de instancia: nombre, stock y sku_producto. stock es un atributo privado

# El producto tiene los métodos: agregar_stock, vender_producto y consultar_stock

# Los metodos agregar_stock y vender_producto precisan un argumento cantidad. 
# El algoritmo debe probar si hay en stock la cantidad de productos que se quieren vender y en caso de ingresar una cantidad erronea (texto) debe lanzar un TypeError

# En caso de querer vender un monto mayor al stock, debe indicar un mensaje de "No hay stock para la venta que desea realizar".

# Debe validar que las cantidades ingresadas sean mayores a cero. Sino no dar validez a lo que ingreso el usuario. Se permiten solo enteros

# El método consultar_stock retorna el stock. Para ello como es un atributo privado recordar usar el método @property 

class Producto:
    conteo_sku = 0
    
    def __init__(self, nombre, stock_inicial):
        self.nombre = nombre
        self._stock = stock_inicial  
        self.sku_producto = Producto.conteo_sku + 1  
        Producto.conteo_sku += 1 

    def agregar_stock(self, cantidad):
        try:
            cantidad = int(cantidad) 
            if cantidad > 0:
                self._stock += cantidad
            else:
                print("La cantidad debe ser mayor a cero.")
        except ValueError:
            raise TypeError("La cantidad debe ser un número entero.")

    def vender_producto(self, cantidad):
        try:
            cantidad = int(cantidad) 
            if cantidad > 0:
                if cantidad <= self._stock:
                    self._stock -= cantidad
                    print(f"Venta realizada. Se vendieron {cantidad} unidades de {self.nombre}.")
                else:
                    print("No hay stock para la venta que desea realizar.")
            else:
                print("La cantidad debe ser mayor a cero.")
        except ValueError:
            raise TypeError("La cantidad debe ser un número entero.")

    @property
    def consultar_stock(self):
        return self._stock  

    
try:
    producto = Producto("Camiseta de boca", 10000)
    print(f"Stock inicial: {producto.consultar_stock}")  
    producto.agregar_stock(500)
    print(f"Stock después de agregar: {producto.consultar_stock}")  
    producto.vender_producto(200)
    print(f"Stock después de vender: {producto.consultar_stock}")  
    producto.vender_producto(2000)  
except ValueError as ve:
    print(f"Error: {ve}")
except TypeError as te:
    print(f"Error: {te}")

# ¿Qué es el Modelo, la Vista y el Controlador? ¿Dónde es su ubicación más común? 
# Mencione ventajas de aplicar este patrón de arquitectura de aplicaciones.

# Desarrolle las respuestas

"Modelo: El Modelo es la parte logico o dicho mas simple el codigo que crea el desarrollador para que cada parte de lo visual y lo funcional corra de una manera adecuada y sin errores (BackEnd) "
"Vista: La vista es la parte visible es la parque que ve el usuario final, ademas se encarga de obtener lo que el usuario acceda a los datos visuales que necesite(FrontEnd) "
"Controlador: Es la parte que se encarga de obtener cada accion que el usuario requiera utilizar en dicho sistema, es decir que da las ordenes a los otros dos componentes para que tengan armonia y este conectados (Back End) "
"Su ubicacion mas comun es en paginas web, aplicaciones movil, juegos, etc"
"Ventajas que tiene: Facilita el desarollo, agiliza el mantenimiento y depuracion, hace mas escalable al programa"




# Abrir la base de datos northwind.db

# Crear una consulta que imprima todas las filas donde el campo City de la entidad Customers sea "London".
# Imprimir la consulta en visual studio code

# Crear otra consulta en la entidad Products que imprima "ProductID", "ProductName" y "Unit"
# Cuando el Price sea mayor a 14
# Imprimir la consulta

# Ingresar a la base de datos en la tabla Categories en el campo CategoryName "ComidaVenezolana" y en Description "Arepas"

# Cerrar la conexion



import sqlite3

conexion = sqlite3.connect("C:\\Users\\alumnomaster3\\Documents\\Northwind.db")
cursor = conexion.cursor()

cursor.execute("SELECT * FROM Customers WHERE City = 'London'")

customers_london = cursor.fetchall()  
for linea in customers_london:
    print(linea)

cursor.execute("SELECT ProductID, ProductName, Unit FROM Products WHERE Price > 14;")
productos = cursor.fetchall()
for linea2 in productos:
    print(linea2)
    
cursor.execute("INSERT INTO Categories (CategoryName, Description) VALUES ('ComidaVenezolana', 'Arepas');")
conexion.commit() 

conexion.close()




# Crear la clase Tarea. La clase es independiente

# Los objetos se crean en su constructor con argumentos nombre y dificultad (número entero).
# La clase tiene un método mágico dunder repr. El método retorna Tarea: {self.nombre}, Dificultad: {self.dificultad}

# Crear la clase Asignacion. La clase es dependiente de Tarea
# La clase en su constructor debe solicitar tarea y horas_estimadas
# El argumento tarea es un objeto Tarea ya creado. La cantidad es la cantidad de tiempo asignado
# La clase tiene un método mágico dunder repr. El metodo devuelve: Asignación de {self.tarea}, Horas Estimadas: {self.horas_estimadas}

# Crear la clase Empleado
# Se crea el objeto con el argumento nombre
# Además en su constructor el objeto inicializa con una lista self.asignaciones vacía. En la lista de asignaciones se cargan objetos Asignacion

# La clase tiene un método mágico dunder repr. El metodo devuelve: Empleado: {self.nombre}, Asignaciones: {self.asignaciones}

# Crear un método a la clase Empleado llamado asignar_tarea. El método tiene como argumento tarea y horas_estimadas
# Cuando se implementa el método se agrega a la lista self.asignaciones un objeto Asignacion
# Ejemplo self.asignaciones.append(Asignacion(tarea, horas_estimadas)). Tanto tarea como horas_estimadas vienen del argumento del método

# Crear dos tareas.
# diseno = (Diseño UI, 5) y codigo = (Implementar API, 8)
# Crear luego un empleado de nombre Andrea
# Al objeto Andrea hacerle el método asignar_tarea.
# Con ese método asignar diseno, 10 y codigo, 25


class Tarea:
    def __init__(self, nombre, dificultad):
        self.nombre = nombre
        self.dificultad = dificultad
    
    def __repr__(self):
        return f"Tarea: {self.nombre}, Dificultad: {self.dificultad}"

class Asignacion:
    def __init__(self, tarea, horas_estimadas):
        self.tarea = tarea
        self.horas_estimadas = horas_estimadas
    
    def __repr__(self):
        return f"Asignación de {self.tarea}, Horas Estimadas: {self.horas_estimadas}"

class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre
        self.asignaciones = []
    
    def __repr__(self):
        return f"Empleado: {self.nombre}, Asignaciones: {self.asignaciones}"
    
    def asignar_tarea(self, tarea, horas_estimadas):
        self.asignaciones.append(Asignacion(tarea, horas_estimadas))
        
        

diseño = Tarea("Diseño UI", 5)
codigo = Tarea("Implementar API", 8)

ivan = Empleado("Ivan")

ivan.asignar_tarea(diseño, 10)
ivan.asignar_tarea(codigo, 25)

print(ivan)