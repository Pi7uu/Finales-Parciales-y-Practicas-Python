# En el programa se pueden enviar mensajes de dos maneras: Mensajes de texto y correo electrónico

# Crear la clase sms. La misma se crea ingresando el atributo "numero_telefono"

# Crear la clase mail. La misma se crea ingresando el nombre_de_usuario. Luego sumarle el dominio "@pioix.edu.ar"
# Sumar nombre_de_usuario + dominio para crear el atributo "correo"

# Crear con polimorfismo el metodo enviar_mensaje

# Cuando se ejecuta el mismo la clase sms pide telefono_destinatario y luego mensaje_sms
# Una vez ingresado imprime por pantalla "Enviando {mensaje_sms} a {telefono_destinatario}" y "Mensaje enviado por {numero_telefono}"

# Cuando se ejecuta enviar_mensaje en la clase mail se pide correo_destinatario y mensaje_correo
# Una vez ingresado se imprime por pantalla "Enviando {mensaje_correo} a {correo_destinatario}" y "Mensaje enviado por {correo}"


class sms:
    def __init__(self, numero_telefono):
        self.numero_telefono = numero_telefono

    def enviar_mensaje(self):
        telefono_destinatario = input("Ingrese el número de teléfono del destinatario: ")
        mensaje_sms = input("Ingrese el mensaje de SMS: ")
        print(f"Enviando {mensaje_sms} a {telefono_destinatario}")
        print(f"Mensaje enviado por {self.numero_telefono}")


class mail:
    def __init__(self, nombre_de_usuario):
        self.nombre_de_usuario = nombre_de_usuario
        self.dominio = "@pioix.edu.ar"

    def enviar_mensaje(self):
        correo_destinatario = input("Ingrese el correo electrónico del destinatario: ")
        mensaje_correo = input("Ingrese el mensaje de correo: ")
        print(f"Enviando {mensaje_correo} a {correo_destinatario + self.dominio}")
        print(f"Mensaje Enviado por {self.nombre_de_usuario + self.dominio}")


mensaje1 = sms("1163582826")
correo = mail("sverthi")

mensaje1.enviar_mensaje()
correo.enviar_mensaje()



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



# Crear la clase mac. La misma inicializa con la nombre del barrio. Para ello se usa la variable "sucursal" 
# Cada sucursal que se crea tiene un identificador. Los identificador van de a no
# Cada sucursal comienza con la variable facturado = 0
# Cada sucursal comienza con un diccionario menu
menu = {"Big Mac":10000,"Cuarto de libra":11000,"Big Tasty":13000,"Mac Pollo":12000}

# Crear un metodo que le permita ingresar una hamburguesa y una cantidad
# Cada venta realizada se suma en lo facturado por la sucursal

# Realizar 3 ventas en una sucursal e imprimir con fprint -> "sucursal", "identificador" y "facturado"

class mac:
    contador = 0
    def __init__(self, sucursal):
        self.sucursal = sucursal
        self.identificador = mac.contador
        mac.contador += 1
        self.facturado = 0
        self.menu = {"Big Mac":10000,"Cuarto de libra":11000,"Big Tasty":13000,"Mac Pollo":12000}

    def vender(self, hamburguesa, cantidad):
        if hamburguesa in self.menu:
            total = self.menu[hamburguesa] * cantidad
            self.facturado += total
            print(f"venta realizada de {cantidad} {hamburguesa} en un total de {total}")
        else:
            print("La hamburguesa no esta en el menu")


sucursal = mac("Pompeya")

sucursal.vender("Big Mac",2)
sucursal.vender("Cuarto de libra",5)
sucursal.vender("Mac Pollo", 7)

print(f"Sucursal {sucursal.sucursal}, Numero {sucursal.identificador} tiene facturado un total de {sucursal.facturado}")

sucursal2 = mac("Lanus")

sucursal2.vender("Whooper",2)
sucursal2.vender("Doble Cuarto de libra",5)
sucursal2.vender("Huevo Dibu Huevo", 7)

print(f"Sucursal {sucursal2.sucursal}, Numero {sucursal2.identificador} tiene facturado un total de {sucursal2.facturado}")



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