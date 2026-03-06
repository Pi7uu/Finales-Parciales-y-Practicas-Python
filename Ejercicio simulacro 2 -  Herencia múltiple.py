# Crea la clase FrontEnd. Cuando se instancie se pide que se ingrese "framework" (React, Angular).
# Debe tener un método de clase llamado desarrollar_interfaz() 
# La misma describe su actividad ("Diseñando la experiencia de usuario usando el framework: {framework}").

# Crea la clase BackEnd. Cuando se instancie se pide que se ingrese "lenguaje" (Python, Node.js, Ruby).
# Debe tener un método de clase llamado gestionar_servidor() 
# La misma actividad ("Creando la lógica del servidor y la conexión a la base de datos usando el lenguaje {lenguaje}.").

# Crea la clase hija FullStack que herede de ambas clases (FrontEnd y BackEnd).

# Crea una instancia de la clase FullStack. 
# Llama a ambos métodos, desarrollar_interfaz() y gestionar_servidor(), utilizando la instancia de la clase FullStack.

class FrontEnd:
    def __init__(self, framework):
        self.framework = framework
    
    def desarrollar_interfaz(self):
        print(f"Diseñando la Experiencia de Usuario usando el framework: {self.framework}")

class BackEnd:
    def __init__(self, lenguaje):
        self.lenguaje = lenguaje

    def gestionar_servidor(self):
        print(f"Creando la Logica del servidor y la conexion a la base de datos usando el lenguaje {self.lenguaje}")

class Fullstack(BackEnd, FrontEnd):
    def __init__(self, lenguaje, framework):
        super().__init__(lenguaje )
        BackEnd.__init__(self, lenguaje)
        FrontEnd.__init__(self, framework)

hola = Fullstack("Python", "Node.js")
hola2 = BackEnd("python")
hola3 = FrontEnd("Node.js")

hola2.gestionar_servidor()
hola3.desarrollar_interfaz()

    