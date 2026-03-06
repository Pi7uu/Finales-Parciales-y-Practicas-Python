# Ejercicio 1. Clases y atributos

# Crear la clase alumno. La misma tiene que tener los atributos nombre, apellido y legajo.

# Crear un objeto para cada alumno de POO 2025. 
# Los mismos son: Xavier Duarte, Marco Gregoretti, Octavio Moyano, Fernando Oviedo y Ivan Verthi
# Colocarles legajos con números aleatorios

# Agregar a la lista alumnos los 5 objetos. Para agregar los 5 objetos juntos puede usar el método Extend.

# Recorrer la lista con un ciclo FOR. Imprimir la lista de presentismo con nombre, apellido y legajo de cada objeto de la lista
'''
estudiantes = []

class alumno:
    def __init__(self, nombre, apellido, legajo):
        self.nombre = nombre
        self.apellido = apellido
        self.legajo = legajo

xd = alumno("Xavier", "Duarte", "1109")
fo = alumno("Fernando", "Oviedo", "1110")
mg  = alumno("Marco", "Gregoretti", "1111")
om = alumno("Octavio", "Moyano", "1112")
iv = alumno("Ivan", "Verthi", "1113")

estudiantes.extend([xd, fo, mg,om,iv])

for i in estudiantes:
    print(i.legajo, i.nombre, i.apellido)
    print(" ")

'''

# Ejercicio clases y métodos

# Crear las clases perro, gato y vaca. Cada clase tiene como atributo patas = 4. También los atributos nombre y color.

# Definir para cada clase el método saludar. Cuando se lo llame el perro devuelve "Guau", el gato "Miau" y la vaca "Muuu"

# Crear 5 objetos, esos objetos deben incluir cada tipo de animal

# Agregar los 5 objetos a la lista veterinaria. Puede usar extend

# Crear una función que salude a todos los animales de la lista por su nombre y que el animal devuelva su saludo
# Ejemplo de devolución: 
# Hola Michi (print con atributo nombre del objeto)
# Miau (método del objeto)

veterinaria = []

class perro:
    def __init__(self, nombre,color):
        self.patas = 4
        self.nombre = nombre
        self.color = color

    def llamar(self):
        print("Guau")


    
perrito = perro("Tomas", "Negro")

class gato:
    def __init__(self, nombre,color):
        self.patas = 4
        self.nombre = nombre
        self.color = color

    def llamar(self):
        print("miau")


    
gatito = gato("Pedro", "Gris")


class vaca:
    def __init__(self, nombre,color):
        self.patas = 4
        self.nombre = nombre
        self.color = color

    def llamar(self):
        print("Muuuu")


    
vaquita = vaca("Lola", "Blanco")

veterinaria.extend([vaquita, gatito, perrito])

def saludarnim(lista):
    for j in lista:
        print(f"Hola {j.nombre}")
        print(j.llamar())


saludarnim(veterinaria)