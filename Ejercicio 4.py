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
