# La empresa de software Techsolutions ofrece sus programas que son objetos. Para ello dispone de la clase software
# Cada objeto tiene un atributo publico empresa = "Techsolutions" y dos atributos privados: nombre y version
# 
# Cree dos objetos: bypassapp version 1.0 y conexiar version 2.5. Con un getter imprima los detalles de ambos software
# 
# La empresa Brink adquiere Techsolutions. Cambia los nombres de los dos programas. bypassapp se llamará bypassbrink y conexiar se llamará brinkconnect
# Con un setter actualizar el nombre de los dos software y del nombre de empresa de cada objeto
# Imprimir los detalles de los dos objetos


class software:
    empresa = "Techsolutions"

    def __init__(self, nombre, version):
        self.__nombre = nombre
        self.__version = version

    def get_detalles(self):
        return f"Empresa: {self.empresa}, Nombre: {self.__nombre}, Version: {self.__version}"
    
    def set_nombre(self, nuevo_nombre):
        self.__nombre = nuevo_nombre

    @classmethod
    def set_empresa(cls, nueva_empresa):
        cls.empresa = nueva_empresa

software1 = software("bypassapp", "1.0")
software2 = software("conexiar", "2.5") 
print(software1.get_detalles())
print(software2.get_detalles()) 
software1.set_nombre("bypassbrink")
software2.set_nombre("brinkconnect")
software.set_empresa("Brink")
print(software1.get_detalles())
