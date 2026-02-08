print ("Selecionne un vehiculo")
print ("1. Pick Up 6.00$")
print ("2. Gandola 7.00$")
print ("3. Mudanzas 10.00$")

opcion = (int(input("Ingrese una opcion:")))
distancia = (float(input("ingrese la distancia en Km deseada (1.50$ por Km):")))

match opcion:
    case 1:
        vehiculo = "Pick Up"
        precio_base = 6.00

    case 2:
        vehiculo = "Gandola"
        precio_base = 7.00

    case 3:
        vehiculo = "Mundazas"
        precio_base = 10.00
        
    case _:
        print ("Opcion Invalida")
        exit ()
        
costo_de_distancia = (distancia * 1.50)
total = (precio_base + costo_de_distancia)

print ("Factura")
print (f"{vehiculo} = {precio_base}$")
print (f"{distancia} * 1.50$ = {costo_de_distancia}$")
print("TOTAL")
print (f"{precio_base}$ + {costo_de_distancia}$ = {total}$")
print (f"TOTAL = {total}$")