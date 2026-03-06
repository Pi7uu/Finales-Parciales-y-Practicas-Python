# Crear un objeto auto
# Cada objeto tiene atributos de instancia marca, modelo, año y color. Año es por defecto 2025
# Marca, modelo y año son protegidos
# Cada objeto tiene el atributo de clase kilometraje = 0 y tanque_nafta = 60. Ambos atributos son privados

# El auto consume 1 litro cada 5 kilometros

# Crear el metodo avanzar que tenga como parametro la cantidad de kilometros. Avanza sólo si dispone la cantidad de litros en el tanque
# Crear otro método cargar. Cómo maximo puede cargar 60 litros
# Crear método revisar kilometraje y revisar tanque_nafta


'''

class auto:
    def __init__(self, marca, modelo, color):
        self._marca = marca
        self._modelo = modelo
        self._anio = 2025
        self.color = color
        self.__kilometraje = 0
        self.__nafta = 60

    def avanzar(self, km):
        if self.__nafta >= (km//5):
            self.__kilometraje = self.__kilometraje + km
            self.__nafta = self.__nafta - (km//5)
            print(f"El kilometraje es {self.__kilometraje}")
            print(f"El tanque dispone de {self.__nafta}")

        else: 
            ("el tanque esta vacio")

    def cargar(self, nafta):
        if (nafta + self.__nafta) <= 60:
            self.__nafta = self.__nafta + nafta
            print(f"El tanque se  lleno y tiene {self.__nafta}litros")
        else:
            print("No podes cargar mas de 60 litros")


    def revisarkm(self):
        print(f"El Kilometraje es {self.__kilometraje}")

    def revisartanque(self):
        print(f"El tanque tiene {self.__nafta}")


autito = auto("Fiat","Duna","Rojo")

autito.avanzar(200)
autito.avanzar(50)
print(" ")
autito.cargar(40)

'''

# La clase base pokemon tiene dos atributos que se ingresan por parametro. Las mismas son nombre y entrenador
# La clase fuego es propia de los pokemon de fuego. Tiene un método que es llamarada. Devuelve (return) "Llamarada"
# La clase volador es propia de los pokemon voladores. Tiene un método que es volar. Devuelve (return) "Ataque volador" 

# Luego de crear las clases crear atributos de clase self.fuego = True y self.volador = true

# El pokemon Charmeleon es un pokemon puro de fuego. 
# La clase charmeleon hereda de la clase fuego y de la clase pokemon

# La evolución de Charmeleon es Charizard
# Charizard es un pokemon de fuego y volador
# La clase charizard hereda de las clases pokemon, fuego y volador

# Cree mediante el uso de MRO las clases Charmeleon y Charizard, que sean hijas de pokemon, fuego y volador
# Cree un objeto para Charmeleon. Hagalo atacar llamarada mencionando el nombre del entrenador y del ataque
# Cree un objeto para Charizard. Hagalo atacar volar y llamarada mencionando el nombre del entrenador y del ataque
'''
class pokemon:
    def __init__(self, nombre, entrenador):
        self.nombre = nombre
        self.entrenador = entrenador

class fuego:
    def __init__(self):
        self.fuego = True

    def llamarada(self):
        return("Golpea con Ataque Llamarada")
                
class volador:
    def __init__(self):
        self.volador = True

    def ataque_volador(self):
        return("Golpea con Ataque Golpeador")


class charmeleon(pokemon,fuego):
    def __init__(self, nombre, entrenador):
        super().__init__(nombre, entrenador)
        fuego.__init__(self)
        
    def atacar_llamarada(self):
        print(f"El entrenador {self.entrenador} le dice a {self.nombre} {self.llamarada()}")


class charizard(pokemon, fuego,volador):
    def __init__(self, nombre, entrenador):
        super().__init__(nombre, entrenador)
        fuego.__init__(self)
        volador.__init__(self)

    def atacar_volador(self):
        print(f"El entrenador {self.entrenador} le dice a {self.nombre} {self.ataque_volador()}")
    def atacar_llamarada(self):
        print(f"El entrenador {self.entrenador} le dice a {self.nombre} {self.llamarada()}")


feoc = charmeleon("Octavio", "Fer")

feoc.atacar_llamarada()

pika = charizard("Pika", "Chu")

pika.atacar_llamarada()
pika.atacar_volador()


'''


# Crear una clase Calendario
# La misma comienza con un atributo calendario que es un diccionario
# La clase deberá tener un método agregar_calendario para agregar una fecha y un texto como clave y valor

# Crear una clase Contactos 
# La misma comienza con un atributo contactos que es un diccionario
# La clase deberá tener un método agregar_contacto 
# En agregar_contacto se ingresa un nombre de contacto y número de teléfono como clave y valor 

# Crear la clase celular que herede de las 2 clases anteriores
# La clase arranca con los parametros marca, modelo y dueño

# Con el método agregar_calendario cargar al mismo {"30-09":"Parcial poo"}
# Con el método agregar_contacto cargar {"Juan":10102020}
# Con el método llamar, llamar a Carlos. 
# Debe imprimir llamando a Carlos , numero : y con el marca modelo

# La misma llama sólo a los teléfonos que estén guardados en contacto
# La clase deberá tener un método que tome como parámetro el nombre de contacto 
# Llamar debe imprimir "llamando al número {valor}"
'''

class Calendario:
    def __init__(self):
        self.calendario = {}

    def agregar_calendario(self, fecha, texto):
        self.calendario.update({fecha:texto})


class Contactos:
    def __init__(self):
        self.contactos = {"fer":12345678, "Pitu":87654321}
    def agregar_contacto(self, nombre, telefono):
        self.contactos.update({nombre:telefono})

class Celular(Calendario, Contactos):
    def __init__(self, marca, modelo, dueño):
        super().__init__(marca, modelo, dueño)
        self.marca = marca
        self.modelo = modelo
        self.dueño = dueño


    def llamar(self):
        contacto = input("Ingrese contacto: ")
        encuentro = False

        for llave, valor in self.contactos.items():
            if contacto == llave:
                print(f"El celular {self.marca} de {self.dueño} llama a {contacto}:{valor}")
                encuentro = True

        if encuentro == False:
            print("La persona Ingresada no pertenece a contactos")
'''