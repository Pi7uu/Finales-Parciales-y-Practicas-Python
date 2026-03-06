import random

#Ejercicio 1
'''
num = int(input("Ingrese un Numero: "))

if (num % 2 == 0):
    print("El numero es par.")
else:
    print("El numero es impar")
    
if(num % 3 == 0):
    print("El numero es divisible por 3")
else:
    print("No se puede dividir por 3")

'''

#Ejercicio 2
'''
categoria = input("Ingrese Categoria (A/B/C): ")
horas = int(input("Ingrese Horas: "))
dias = int(input("Ingrese Dias trabajados: "))
'''


#Ejercicio 3
'''
temp = float(input("Ingrese temperatura: "))
unidad = input("Ingrese Unidad (C, K, F): ").upper

if unidad == "C":
    c = temp
    f = (temp * 9/5) + 32
    k = temp + 273.15
elif unidad == "K":
    c = temp - 273.15
    f = (c * 9/5) + 32
    k = temp
elif unidad == "F":
    c = (temp - 32) * 5/9
    f = temp
    k = c + 273.15
else:
    print("Poner Unidad Valida")
    

print(f"Temperatura celcius es: {c} °C")
print(f"Temperatura Fahrenheit es: {f} °F")
print(f"Temperatura Kelvin es: {k} °K")


'''

#Ejercicio 4
'''
anio = int(input("Ingrese Año: "))

if (anio % 4 == 0 and anio % 100 != 0):
    print("Es Bisiesto")
else:
    if(anio % 400 = 0):
        print("Es bisiesto")
    else:
        print("No es bisiesto")
     '''
     
#Ejercicio 5
'''
mes = int(input("Ingrese Numero del mes: "))
anio = int(input("Ingrese Año: "))

if mes == 2:
    if (anio % 4 == 0 and anio % 100 != 0):
        print("Tiene 29 días.")
    else:
        print("Tiene 28 días.")

elif mes == 4 or mes == 6 or mes == 11:
    print("Tiene 30 dias")
else:
    print("Tiene 31 dias")
'''

#Ejercicio 6



numero = int(input("Ingrese Numero: "))

for i in range(1,13):
    print(numero * i)