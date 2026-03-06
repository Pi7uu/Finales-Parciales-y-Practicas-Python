# Ejercicio 1. Herencia

# Usted debe una clase coche_electrico_automático.
# Dicha clase es hija de las clases motor_electrico y transmision_automatica
# La clase coche_electrico_automático debe heredar métodos y atributos de las clases padre.

# motor_electrico tiene como atributo que el usuario ingresa potencia. ej: "150 kW"
# motor_electrico tiene como método cargar_bateria. Dicho método no precisa argumentos. Imprime el mensaje "Cargando batería"

# transmision_automática tiene como atributo por defecto self.transmision = "automática"
# transmision_automática tiene como método conducir. Dicho método no precisa argumentos. Imprime el mensaje "Avanzando"

# coche_electrico_automático tiene como atributo que el usuario ingresa nombre_modelo
# coche_electrico_automático tiene como método propio detalles, que no precisa argumento. El método detalles imprime: nombre_modelo, transmisión y potencia.

# Crear un coche_electrico_automatico "Tesla ModelX" de 760kW.
# Cargarle la batería, hacerlo conducir y pedirle los detalles.

class motor_electrico:
    def __init__(self, potencia):
        self.potencia = potencia

    def cargar_bateria(self):
        print("Cargando batería") 

class transmision_automatica:
    def __init__(self):
        self.transmision = "automática"

    def conducir(self):
        print("Avanzando")

class coche_electrico_automatico(motor_electrico, transmision_automatica):
    def __init__(self, nombre_modelo, potencia):
        motor_electrico.__init__(self, potencia)
        transmision_automatica.__init__(self)
        self.nombre_modelo = nombre_modelo

    def detalles(self):
        print(f"Modelo: {self.nombre_modelo}, Transmisión: {self.transmision}, Potencia: {self.potencia}")

coche = coche_electrico_automatico("Tesla ModelX", "760 kW")
coche.cargar_bateria()
coche.conducir()
coche.detalles()