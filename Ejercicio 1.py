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