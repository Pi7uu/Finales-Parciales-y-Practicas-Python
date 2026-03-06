'''
numero = int(input("Ingrese Numero: "))

numero1 = 0

for i in range(1, 11):
    resultado = numero * i
    print(resultado)

'''
''' 
n1 = int(input("Ingrese Numero 1: "))
n2 = int(input("Ingrese Numero 2: "))

for i in range(n1, n2, 2):
    print(i)

 '''  
'''
fac = int(input("Ingrese Numero: "))

resultado = 1
      
for i in range(1, fac + 1):
    resultado *= i
    print(resultado)'''
'''
nivel = int(input("Ingrese Nivel: "))

simbolo = "*"

for i in range(nivel + 1):
    dibujo = simbolo * nivel
    print(dibujo)
'''
'''
cantidad = int(input("Ingrese un numero: "))

simbolo = "*"
espacio = " "
impar = -1

for i in range(cantidad + 1):
    print(espacio * cantidad, simbolo * impar)
    cantidad -= 1
    impar += 2
'''
'''
nivel = int(input("Ingrese Nivel: "))
paredes = f"|   piso{nivel}     |"
piso = "-------------"
xd = 1
for i in range(nivel + 1):
    dibujo = paredes * nivel
    
    print(dibujo)
'''
'''
niveles = int(input("Ingrese niveles: "))

# Mostrar los niveles desde el superior hasta el inferior
for i in range(niveles, 0, -1):
    print("|" + "-"*10 + "|")
    print(f"|  nivel {i}  |")

# Mostrar la planta baja (PB)
print("|" + "-"*10 + "|")
print("|    PB     |")
print("|" + "-"*10 + "|")
'''

'''
while True:
    poliza_anual = float(input("Póliza anual: "))
    
    if poliza_anual == 0:
        print("--fin--")
        break
    
    meses_adeudados = int(input("Meses adeudados: "))
    
    # Calcular deuda proporcional
    deuda = (poliza_anual / 12) * meses_adeudados
    print(f"Debe: {deuda:.0f}")'''


'''

suma = 0
cant = 0
mayor = 0
menor = 0

temp = float(input("Ingrese temperatura (-1 para salir): "))

if 10 <= temp <= 50:
    mayor = temp
    menor = temp
    suma = temp
    cant = 1
else:
    print("Temperatura fuera de rango o sin datos válidos.")
    
while temp != -1:
    temp = float(input("Ingrese temperatura (-1 para salir): "))
    if temp == -1:
        break
    if 10 <= temp <= 50:
        suma += temp
        cant += 1
        if temp > mayor:
            mayor = temp
        if temp < menor:
            menor = temp
    else:
        print("Fuera de rango")

if cant > 0:
    print("Mayor:", mayor)
    print("Menor:", menor)
    print("Cantidad:", cant)
    print("Promedio:", suma / cant)
else:
    print("No se ingresaron temperaturas válidas.")
'''


'''
    # Pedir número N al usuario
N = int(input("Ingrese un número entero mayor o igual a 1: "))

# Definir cuántos renglones mostrar: 3 o menos si N < 3
cantidad = 3 if N >= 3 else N

print("N\tN*2\tN/2\tDivisible por 3")
for i in range(cantidad):
    num = N - i
    mult = num * 2
    div = num / 2
    divisible = "S" if num % 3 == 0 else "N"
    print(f"{num}\t{mult}\t{div}\t{divisible}")'''

 

    '''

inicio = int(input("Ingrese el número inicial: "))

print("Número Par Impar Múltiplo3 Primo")

for n in range(inicio, inicio + 6):
    par = "X" if n % 2 == 0 else ""
    impar = "X" if n % 2 != 0 else ""
    multiplo3 = "X" if n % 3 == 0 else ""
    
    # Primalidad simple: no es primo si es menor a 2 o tiene divisor hasta n-1
    primo = ""
    if n > 1:
        es_primo = True
        for i in range(2, n):
            if n % i == 0:
                es_primo = False
                break
        if es_primo:
            primo = "X"

    print(n, par, impar, multiplo3, primo)

    '''


n = int(input("Cantidad de ventas: "))

c1 = 0  # <= 200
c2 = 0  # >200 y <400
c3 = 0  # >=400

for _ in range(n):
    v = float(input())
    if v <= 200:
        c1 += 1
    elif v < 400:
        c2 += 1
    else:
        c3 += 1

print("Ventas <= 200:", c1)
print("Ventas > 200 y < 400:", c2)
print("Ventas >= 400:", c3)




pares = 0
impares = 0

for i in range(15):
    num = int(input(f"Número {i+1} (0 a 99): "))
    while num < 0 or num > 99:
        num = int(input("Número inválido. Intente otra vez (0 a 99): "))
    if num % 2 == 0:
        pares += 1
    else:
        impares += 1

print("Cantidad pares:", pares)
print("Cantidad impares:", impares)



# Inicializamos contadores y sumas para cada categoría
cantidad_a = 0
suma_a = 0
cantidad_b = 0
suma_b = 0

while True:
    peso = float(input("Ingrese peso de la caja (0 para terminar): "))
    if peso == 0:
        break
    if 50 <= peso <= 99:
        cantidad_a += 1
        suma_a += peso
    elif 100 <= peso <= 200:
        cantidad_b += 1
        suma_b += peso

total_cajas = cantidad_a + cantidad_b

promedio_a = suma_a / cantidad_a if cantidad_a > 0 else 0
promedio_b = suma_b / cantidad_b if cantidad_b > 0 else 0

porcentaje_a = (cantidad_a / total_cajas) * 100 if total_cajas > 0 else 0
porcentaje_b = (cantidad_b / total_cajas) * 100 if total_cajas > 0 else 0

print(f"Cajas categoría A: {cantidad_a} - Promedio: {promedio_a:.2f} g - Porcentaje: {porcentaje_a:.2f}%")
print(f"Cajas categoría B: {cantidad_b} - Promedio: {promedio_b:.2f} g - Porcentaje: {porcentaje_b:.2f}%")


import random

numero_secreto = random.randint(1, 10)
intento = int(input("Adiviná un número del 1 al 10: "))

if intento == numero_secreto:
    print("¡Adivinaste!")
else:
    print("No, el número era", numero_secreto)



    import random

numero_secreto = random.randint(1, 10)
encontrado = False

print("Adiviná el número del 1 al 10. Tenés 5 intentos.")

for i in range(5):
    intento = int(input(f"Intento {i + 1}: "))

    if intento == numero_secreto:
        print("¡Adivinaste!")
        encontrado = True
        break
    elif intento < numero_secreto:
        print("El número secreto es MAYOR.")
    else:
        print("El número secreto es MENOR.")

if not encontrado:
    print(f"Se acabaron los intentos. El número era {numero_secreto}.")