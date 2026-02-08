letra = input("Ingrese un carácter: ")

if len(letra) != 1:
    print("Por favor ingrese solo un carácter")
else:
    if letra.lower() in "aeiou":
        print("Es una vocal")
    else:
        print("No es una vocal")
