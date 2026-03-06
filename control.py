import random


#ej 1
'''
n1 = int(input("Ingrese primer numero: "))
n2 = int(input("Ingrese segundo numero: "))

for i in range(n1, n2, 2):
    print (i)
'''
#ej2
'''
numero = int(input("Ingrese Numero: "))

for i in range(1,13):
    print(numero * i)
'''

#ej3

#ej4
'''
x = 2

while (x <= 50):
    x += random.randint(5, 15)

    if (x > 50):
        break # rompe la estructura del bucle while o for
    else:
        print(x)
'''
#ej5

cantidad = int(input("Ingrese un numero: "))

simbolo = "*"
espacio = " "
impar = -1
'''
for i in range(cantidad):
    print(cantidad * 10 * simbolo)

'''
#B
'''
for i in range(cantidad + 1):
    print(simbolo * i)
'''

#C
'''
for i in range(cantidad + 1):
    print(espacio * cantidad, i * simbolo )
    cantidad -= 1

'''

#D 


for i in range(cantidad + 1):
    cantidad -= 1
    impar += 2
    print(espacio * cantidad, simbolo * impar)
    
