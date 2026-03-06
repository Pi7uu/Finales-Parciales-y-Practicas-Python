#4

frase = input("Ingrese Frase: ")
cont=0
#frase_len = len(frase)-1
frase_formateada = ""

frase = frase.lower()

for i in frase:
    if (i ==  " "):
     frase = frase.replace(i, "")
    else:
        frase = frase.replace("á","a")
        frase = frase.replace("é" , "e")
        frase = frase.replace("í", "i")
        frase = frase.replace("ó", "o")
        frase = frase.replace("ú", "u")
print(frase)



for j in range(len(frase)//2):
    if(frase[j] == frase[len(frase) -1 - j]):
        cont += 1
if (cont == len(frase)//2):
    print("es")
else:
    print("Noes")