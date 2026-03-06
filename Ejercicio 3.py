# La inmobiliaria vende casas. 
# Para ello dispone de la clase vivienda que tiene como atributos privados:calle, altura y precio.
# Configurar con decoradores un getter que indique la calle, altura y precio
# Configurar un setter para actualizar el precio

class vivienda:
    def __init__(self, calle, altura, precio):
        self.__calle = calle
        self.__altura = altura
        self.__precio = precio

    @property
    def datos(self):
        return (f"direccion {self.__calle} {self.__altura} y el precio es {self.__precio}")
    
    @property
    def precio(self):
        return self.__precio
    
    @precio.setter
    def precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
        else:
            print(f"El precio debe ser mayor a 0")

casa = vivienda("Talcahuano", 4114, 100000)

print(casa.datos)
print(casa.precio)
casa.precio = 10
print(casa.precio)
casa.precio = -5
print(casa.precio)
