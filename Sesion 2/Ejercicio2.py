# ejercicio 2


def calcular_precio_con_iva(precio_base: float, tasa_iva: float = 0.16) -> float:
    monto_iva: float = precio_base * tasa_iva
    precio_final: float = precio_base + monto_iva
    return round(precio_final, 2)


# Función de presentación del ticket
def generar_ticket(producto: str, precio_base: float, cantidad: int = 1) -> None:
    precio_unitario_iva = calcular_precio_con_iva(precio_base)
    total_pagar = round(precio_unitario_iva * cantidad, 2)
    
    print(f"Producto: {producto}")
    print(f"Precio base: ${precio_base:.2f} | Con IVA (16%): ${precio_unitario_iva:.2f}")
    print(f"Cantidad: {cantidad} -> Total a pagar: ${total_pagar:.2f}")
    # Verificamos el tipo que Python infirió en tiempo de ejecución
    print(f"[Tipo inferido por Python para el total: {type(total_pagar).__name__}]\n")



print("--- SISTEMA PUNTO DE VENTA (POS) ---\n")
generar_ticket("Teclado Mecánico", 850.0, 2)

# Python no marca error
generar_ticket("Mouse Inalámbrico", 320, 1)

#  si pasamos un entero sigue funcionando normal
resultado_prueba = calcular_precio_con_iva(1000)
print(f"Prueba rápida con $1000 -> Resultado: ${resultado_prueba} (Tipo: {type(resultado_prueba)})")