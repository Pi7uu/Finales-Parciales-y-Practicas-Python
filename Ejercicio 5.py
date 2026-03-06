# Crear la clase restaurant. La misma tiene como dato de ingreso el nombre
# La clase tiene una lista menu que comienza vacía
# Crear el método para agregar comidas a la lista menu

# Crear el método especial para que, usando el método len, indique la cantidad de comidas que ofrecen el restaurante
# Crear el método especial para que, usando el método print, indique el nombre del restaurante
class restaurant:
    def __init__(self, nombre):
        self.nombre = nombre
        self.menu = []

    def agregar_comidas(self, comida):
        self.menu.append(comida)
    
    def __len__(self):
        return len(self.menu)

    def __str__(self):
        return f"El Restaurant se llama: {self.nombre}"

bodegon = restaurant("Bodegon N12")

bodegon.agregar_comidas("Milanesa")
bodegon.agregar_comidas("Gnoquis")
bodegon.agregar_comidas("Empanadas")

print(f"La cantidad de comidas que hay: {len(bodegon)}")

print(bodegon)