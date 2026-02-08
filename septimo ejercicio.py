metodo = int((input("Ingrese un Metodo de pago: \n 1.Pago Movil \n 2.Tarjeta \n Seleccion:")))

if metodo == 1:
    clave = ((input("Ingrese Clave de validacion correspondiente: \n - 8 caracteres (pago Movil) \n Clave: ")))
    if len(clave) == 8 and clave.isdigit():
        print ("Clave valida")
    else:
        print ("Clave Invalida")
              
elif metodo == 2:
    clave = ((input("Ingrese Clave de validacion correspondiente: \n - 16 Carcteres (Tarjeta) \n Clave: ")))
    
    if len(clave) == 16 and clave.isdigit():
        print ("Clave Valida")
    else:
        print ("Clave invalida")

else:
    print ("Opcion No Valida")