    # La empresa contrata dos tipos de empleados: contratados y jornaleros.

    # Los contratados están en relación de dependencia. Tienen un sueldo mensual.
    # La clase contratado se crea ingresando el "nombre" y el "sueldo". 
    # Comienza con un atributo facturado que comienza en cero. Comienza con un diccionario Recibos vacío.

    # Los jornaleros cobran su sueldo mensual según las horas trabajadas y el valor por hora.
    # La clase jornalero se crea ingresando el "nombre" y "valor_hora". 
    # Comienza con un atributo facturado que comienza en cero. Comienza con un diccionario Recibos vacío.

    # Crear con polimorfismo un método para cada clase pagar_salario con parámetros de entrada mes y año para ambos.
    # Dentro del método pagar_salario del jornalero pedir también al usuario que ingrese horas trabajadas en el mes. 
    # Luego calcular salario (horas * valor_hora).

    # Para ambos cuando se ejecuta calcular_salario sumar el salario del mes en la variable facturado
    # Cargar en el diccionario recibos {mes+"/"+año:salario}. Recordar usar el método string para mes y año.



class Contratado:
    def __init__(self, nombre, sueldo):
        self.nombre = nombre
        self.sueldo = sueldo
        self.facturado = 0
        self.recibos = {}

    def pagar_salario(self, mes, año):
        salario = self.sueldo
        self.facturado += salario
        self.recibos[f"{mes}/{año}"] = salario
        print(f"Salario de {self.nombre} para {mes}/{año}: {salario} pesos.")

class Jornalero:
    def __init__(self, nombre, valor_hora):
        self.nombre = nombre
        self.valor_hora = valor_hora
        self.facturado = 0
        self.recibos = {}

    def pagar_salario(self, mes, año):
        horas_trabajadas = int(input(f"Ingrese las horas trabajadas por {self.nombre} en {mes}/{año}: "))
        salario = horas_trabajadas * self.valor_hora
        self.facturado += salario
        self.recibos[f"{mes}/{año}"] = salario
        print(f"Salario de {self.nombre} para {mes}/{año}: {salario} pesos.")

fer = Contratado("fer", 3000000)
xavi = Jornalero("xavi", 25000)

fer.pagar_salario("10", "2025")

xavi.pagar_salario("10", "2025")

print("Recibos de contratado1:", fer.recibos)
print("Recibos de jornalero1:", xavi.recibos)



