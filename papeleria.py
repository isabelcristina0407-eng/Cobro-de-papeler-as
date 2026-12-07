print("Papelería S.A.S")

while True:
    nombre_comprador = input("Ingrese el nombre del comprador: ")

    if nombre_comprador.replace(" ", "").isalpha():
        break
    else:
        print("Ingrese un nombre válido. Solo debe contener letras y no puede estar vacío.")
print(f"Bienvenid@, {nombre_comprador}. A continuación, verá la lista de productos disponibles con sus respectivos valores.")
# Productos
productos = {
    "1": ("tijeras", 2500),
    "2": ("caja de lapices x 12", 14000),
    "3": ("lapices", 1200),
    "4": ("cuadernos", 7000),
    "5": ("borrador", 700),
    "6": ("sacapuntas", 1000),
    "7": ("portaminas 0.5",4500),
    "8": ("regleta", 3200),
    "9": ("caja de marcadores x 12", 15500)
}

carrito_de_compras = []

# Agregar productos
while True:

    print("\n=== Lista de productos ===")

    for key, value in productos.items():
        print(f"{key}. {value[0]} (${value[1]})")

    opcion = input("Seleccione el producto (1-9) o 0 para terminar: ")

    if opcion == "0":
        break

    if opcion in productos:

        nombre, precio = productos[opcion]

        # cantidad
        while True:

            try:
                cantidad = int(input("Ingrese la cantidad que desea comprar: "))

                if cantidad >= 1:
                    break
                else:
                    print("Debe ingresar al menos una (1) unidad por producto.")

            except ValueError:
                print("Debe ingresar un número válido")

        print(f"Compraste {cantidad} unidades de {nombre}")

        carrito_de_compras.append((nombre, precio, cantidad))

    else:
        print("Debe seleccionar una opción válida.")

# Si no compró nada
if not carrito_de_compras:
    print("No se realizaron compras.")
    exit()

# Cálculos
subtotal = 0
total_cantidad = 0

print("\n====== Factura de compra ======")

print("Métodos de pago disponibles:")
print("1. Efectivo")
print("2. Tarjeta de crédito")
print("3. Transferencia bancaria")
print("4. Tarjeta de débito")

while True:
    metodo_pago = input("Seleccione el método de pago (1-4): ")

    if metodo_pago == "1":
        print(f"=======Ha seleccionado pago en efectivo=========")
        break
    elif metodo_pago == "2":
        print(f"=======Ha seleccionado pago con tarjeta de crédito=========")
        break
    elif metodo_pago == "3":
        print(f"=======Ha seleccionado pago por transferencia bancaria=========")
        break
    elif metodo_pago == "4":
        print(f"=======Ha seleccionado pago con tarjeta de débito=========")
        break
    else:
        print("Opción inválida. Por favor, seleccione un método de pago válido.")
    
for item in carrito_de_compras:

    nombre, precio, cantidad = item

    total_producto = precio * cantidad

    subtotal += total_producto
    total_cantidad += cantidad

    print(f"{nombre} - ${precio} x {cantidad} = ${total_producto}")

# Descuento
if total_cantidad >= 30:
    descuento = subtotal * 0.10
    print("¡Felicidades! Has obtenido un descuento del 10%.")
else:
    descuento = 0
    print("No se aplica ningún descuento.")

subtotal_desc = subtotal - descuento

total = subtotal_desc 

# Totales
print("\n" + "©" * 90)
print("                                RESUMEN DE LA COMPRA")
print("©" * 90)

print(f"Método de pago seleccionado: Usted ha seleccionado la opción {metodo_pago} ({['Efectivo', 'Tarjeta de crédito', 'Transferencia bancaria', 'Tarjeta de débito'][int(metodo_pago) - 1]})")

print(f"\nSubtotal: ${subtotal:,.0f}")
print(f"Descuento: ${descuento:,.0f}")
print(f"TOTAL A PAGAR: ${total:,.0f}")

print(f"¡Gracias por su compra, {nombre_comprador}! Vuelva pronto.")
