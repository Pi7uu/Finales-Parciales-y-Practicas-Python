#Crear la función cuadrado(numero) en la cual se ingrese un número como argumento y se devuelva el cuadrado
#Llamar a la función creada e imprimir el resultado

'''
def cuadrado(numero):
    print(f"El cuadrado es {numero*numero}")
    

numero = int(input("Ingrese Numero: "))
cuadrado(numero)'''

# Crear un programa que solicite al usuario un numero y la potencia deseada
# Usando la función calculo(base,exponente) devuelva la operación deseada.

#Comentario: Recordar que el operador de potencia en Python es el **.  La operación es base **exponente

'''
def potencia(numero1, numero2):
    print(f"La Potencia es: {numero1 ** numero2}")

numero1 = int(input("Ingrese Numero 1: "))
numero2 = int(input("Ingrese Numero 2: "))

potencia(numero1, numero2)
'''

# Crear una función saludar que cuando se la llame lleve el argumento un nombre de una persona
# La función debe devolver un saludo a la persona 


'''
def saludo(nombre):
    print(f"Hola, bienvenido {nombre}.")


nombre = input("Ingrese su nombre para un saludo personalizado: ")
saludo(nombre)
'''

# Dada la lista crear una función "Duplicar" que tenga como input la lista dada [Duplicar(lista)] y devuelva una lista con cada valor de la lista original duplicado (multiplicado por dos)

# Consejo: Usar ciclo FOR con range y usar función len para contar los elementos de la lista

# Ejemplo a la lista = [1,2,3,4] debe devolver lista = [2, 4, 6, 8]

'''
lista1 = [1,2,3,4]


def duplicado(lista1):
    for i in range(0, len(lista1)):
        lista1[i] = lista1[i] * 2
    return

duplicado(lista1)
print(lista1)
'''


# Crear una función con la cual el usuario ingrese un número y el programa devuelva en una lista los divisores.

# Comentario: Los divisores de un número natural son los números naturales que lo pueden dividir, resultando de cociente otro número natural y de resto 0.
# Por ejemplo los divisores del número 10 son = (10,5,2,1)

# Consejo: Usar un condicional, usar un contador descendente y usar la operación División(resto) % . Agregar los divisores a una lista con el método append

# Si número ingresado % divisor(variable) = 0 es divisor

'''
numero = int(input("Ingrese Numero: "))


def divisores(numero):
    if numero > 1:
        for i in range(numero, 0, -1):
            if numero % i == 0:
                print(f"{i} es divisor de {numero}")

    else:
        print("mal")

divisores(numero)
lista = []

'''


# Crear la funcion función factorial, que se ingrese un número y se calcule el factorial

# Ejemplo factorial de 5 = 5! = 5*4*3*2*1= 120

# Consejo: En la definición de la función, crear una variable que valga 1 y que se vaya multiplicando por los valores. Por otro lado el FOR que vaya desde 1 hasta numero ingresado + 1

'''
def factorial(numero):
    n = 1

    for i in range(1, numero+1):
       facto = n * i
    print(facto)


numero = int(input("Ingrese Numero: "))

factorial(numero)'''


# Crear la función promedio() de una lista que el usuario cree usando las funciones predefinidas sum y len

# Consejo: Para agregar valores a la lista creada utilizar el método lista.append(valor)

# Recordar que el promedio será la suma de los valores de la lista (sum(lista)) dividido la cantidad de elementos de la lista (len(lista)
lista = [2,2,2,2,2]

def promedio(lista):
    cantidad = len(lista)
    suma = sum(lista)
    promedio = suma // cantidad

    return promedio

promedios = promedio(lista)
print(promedios)