
# ejercicio 1

# Lista 
productos = [
    {"nombre": "Teclado Mecánico", "precio": 850, "disponible": True},
    {"nombre": "Mouse Inalámbrico", "precio": 320, "disponible": True},
    {"nombre": "Monitor 24 pulgadas", "precio": 2800, "disponible": False},  
    {"nombre": "Audífonos Gamer", "precio": 650, "disponible": True},
    {"nombre": "Memoria USB 64GB", "precio": 180, "disponible": True},
    {"nombre": "Cámara Web HD", "precio": 540, "disponible": False},      
    {"nombre": "Tapete XXL", "precio": 250, "disponible": True}
]

print("--- PRODUCTOS DISPONIBLES EN TIENDA ---")

# Guardamos los disponibles en una lista aparte para que el usuario pueda elegir por número
disponibles = []

for producto in productos:
    if producto["disponible"]:
        disponibles.append(producto)
        numero = len(disponibles)
        print(f"{numero}. {producto['nombre']} - ${producto['precio']}")

print("\n---------------------------------------")

# El usuario elige el producto y la cantidad
opcion = int(input("Ingresa el número del producto que quieres comprar: "))
cantidad = int(input("¿Cuántas unidades deseas llevar?: "))

# Validamos que el número elegido exista e
if 1 <= opcion <= len(disponibles):
    elegido = disponibles[opcion - 1]
    total = elegido["precio"] * cantidad
    print(f"\nResumen: {cantidad}x {elegido['nombre']} = Total a pagar: ${total}")
else:
    print("\nOpción no válida. Debes elegir un número de la lista.")