while True:
    try:
        venta = float(input("valor de las malas?"))
        costo = float(input("costo de mantenimiento de cada mala?"))
        print(venta)
        print(costo)
        break
    except ValueError:
        print('caracter invalido tonto')    

ganancia = venta-costo
if ganancia <0:
    print(f"menor andas perdiendo {ganancia} bolos")
elif ganancia >0:
    print(f"andas ganando {ganancia} bolos, enorabuena :v")
else:
    print("entablao")
        