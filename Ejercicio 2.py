# Crear una clase maquina_gaseosas. 
# La misma tiene una lista con bebidas disponibles en la maquina.
# bebidas = ["Coca cola","Pepsi","Sprite","7UP","Fanta"]
# Tiene un método entregar_bebida. Precisa como argumento una bebida disponible

# Crear la clase maquina_snacks
# La misma tiene una lista con los snacks disponibles en la maquina.
# snacks = ["Lays","Don Satur","Jorgito","Yummy","Mogul"]
# Tiene un método entregar_snack. Precisa como argumento un snack disponible

# Crear la clase hija maquina_expendedora que tenga como padre a maquina_gaseosas y maquina_snacks
# Instanciar la clase y llamar a los métodos servir_bebida() y servir_snack()

class maquina_gaseosas:
    def __init__(self):
        self.bebidas = ["Coca Cola", "Pepsi", "Sprite", "7UP", "Fanta"]


    def entregar_bebida(self, bebidas):
        if bebidas in self.bebidas:
            print(f"Entregando {bebidas}")
        else:
            print(f"La bebida no se encuenta")


class maquina_snacks:
    def __init__(self):
        self.snacks = ["Lays", "Don Satur", "Jorgito", "Yummy", "Mogul"]


    def entregar_snack(self, snacks):
        if snacks in self.snacks:
            print(f"Entregando {snacks}")
        else:
            print(f"El Snack no se encuenta")

class maquina_expendedora(maquina_gaseosas, maquina_snacks):
    def __init__(self):
        maquina_gaseosas.__init__(self)
        maquina_snacks.__init__(self)
    
    def servir_bebida(self, bebida):
        return self.entregar_bebida(bebida)
    
    def servir_snack(self, snack):
        return self.entregar_snack(snack)


maquina = maquina_expendedora()

maquina.servir_bebida("Coca cola")
maquina.servir_snack("Yummy")