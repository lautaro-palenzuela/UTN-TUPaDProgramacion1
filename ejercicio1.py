total_con_descuento = 0
total_sin_descuento = 0
precio_final = 0

nombre = input("Ingrese el nombre del cliente: ")
while not nombre.isalpha():
    print("Nombre inválido.")
    nombre = input("Vuelva a ingresar el nombre del cliente: ")

cant_productos = input("Ingrese la cantidad de productos a comprar: ")
while not cant_productos.isdigit() or int(cant_productos) <= 0:
    print("El número ingresado no es válido.")
    cant_productos = input("Vuelva a ingresar la cantidad de productos a comprar: ")
cant_productos = int(cant_productos)

for i in range(cant_productos):
    print(f"Producto {i+1}")
    precio = input("Ingrese el precio del producto: ")
    while not precio.isdigit():
        print("El número ingresado no es valido.")
        precio = input("Vuelva a ingresar el precio: ")
    precio = int(precio)
    
    descuento = input("¿Tiene descuento? (S/N): ")
    descuento = descuento.lower()
    while descuento != "s" and descuento != "n":
        print("Dato invalido")
        descuento = input("Ingrese S o N: ")
    descuento = descuento.lower()

    total_sin_descuento += precio
    if descuento == "s":
        precio_final = precio * 0.9
    else:
        precio_final = precio
    total_con_descuento += precio_final

ahorro = total_sin_descuento - total_con_descuento

promedio = total_con_descuento / cant_productos


print("-----------------------------------------------")
print("Cliente:", nombre)
print("Cantidad de productos:", cant_productos)
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")
print("-----------------------------------------------")