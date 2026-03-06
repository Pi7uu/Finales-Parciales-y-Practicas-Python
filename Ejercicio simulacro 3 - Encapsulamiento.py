# El sitio web usa la clase socio. Se instancia el objeto con usuario y contraseña. Ambos atributos son privados
# Crear un getter para obtener el usuario usando decoradores @property. Debe retornar el usuario
# Crear un getter primero con property que no retorne nada y luego setter para actualizar la contraseña

class socio:
    def __init__(self, usuario, contraseña):
        self.__usuario = usuario
        self.__contraseña = contraseña

    @property
    def get_usuario(self):
        return self.__usuario
    
    @property
    def cambiar_contraseña(self):
        return 
    
    @cambiar_contraseña.setter
    def cambiar_contraseña(self, contraseña):
        self.__contraseña = contraseña 



pitu = socio("Pitu", "1234")
    
print(pitu.get_usuario)

pitu.cambiar_contraseña = "1234"