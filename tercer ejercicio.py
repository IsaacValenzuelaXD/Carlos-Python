producto = str(input("ingrese el nombre del producto"))
ventas = int(input("ingrese ventas del producto"))
precio = float(input("ingrese precio del producto"))
datos_del_producto=(producto,ventas,precio)
print(f"{datos_del_producto[0]} tiene {datos_del_producto[1]} ventas y un {datos_del_producto[2]}$")
print('\n')

print(f"{datos_del_producto} todo el pack completo")