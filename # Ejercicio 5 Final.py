# Crear la clase empleado. La misma se inicializa con el nombre del empleado
# Tiene un atributo de clase legajo que inicializa en cero. Cada empleado que se crea aumenta el legajo en 1
# Tiene un método mágico dunder __str__  que imprime el nombre y el legajo del empleado

# Crear la clase departamento. La misma se inicializa con el nombre del sector. Ejemplo: compras, ventas, sistemas, logistica
# La clase se inicializa con una lista integrantes vacía
# Tiene un método incorporar(empleado) que incorpora a la lista integrantes objetos de tipo empleado
# Tiene un método mágico dunder __len__  que imprime la cantidad de empleados que hay en el departamento

# Crear 3 objetos empleados
# Crear 1 departamento
# Incorporar los 3 empleados al departamento
# Imprimir por pantalla con print alguno de los objetos empleado
# Mostrar por pantalla con len la cantidad de integrantes que tiene el departamento

class empleado:
    legajo = 0

    def __init__(self, nombre):
        self.nombre = nombre
        empleado.legajo += 1
        self.legajo = empleado.legajo

    def _str__(self):
        return f"Empleado: {self.nombre}, legajo: {self.legajo}"
    
class departamento:
    integrantes = []
    def __init__(self, nombre_sector):
        self.nombre_sector = nombre_sector

    def incorporar(self, empleado):
        self.integrantes.append([empleado])
    
    def __len__(self):
        return len(self.integrantes)
    

empleado1 = empleado("Ivan Verthi")
empleado2 = empleado("Xavier Duarte")
empleado3 = empleado("Octavio Moyano")
depa = departamento("Sistemas")
depa.incorporar(empleado1)
depa.incorporar(empleado2)
depa.incorporar(empleado3)
print(len(depa))