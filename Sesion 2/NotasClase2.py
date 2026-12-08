# ==========================================
# APUNTES DE ESTUDIO - SESIÓN 2
# Tema: Funciones y herramientas avanzadas
# ==========================================

# --- 1. FUNCIONES BÁSICAS ---
# Son bloques de código con un nombre que puedes reutilizar cuando quieras.
def saludar(nombre="Invitado"):  # Tiene un valor por defecto si no le pasas nada
    return f"Hola, {nombre}"

print(saludar("Brandon"))


# --- 2. FUNCIONES AVANZADAS (*args y **kwargs) ---
# Sirven cuando no sabes exactamente cuántos datos te van a enviar.

# *args: Recibe muchos valores sueltos y los guarda como una tupla
def sumar_todo(*numeros):
    return sum(numeros)

print("Suma:", sumar_todo(5, 10, 20, 3))

# **kwargs: Recibe datos con nombre (clave=valor) y los guarda como diccionario
def mostrar_perfil(**datos):
    for clave, valor in datos.items():
        print(f"{clave}: {valor}")

mostrar_perfil(nombre="Brandon", lenguaje="Python", nivel="Intermedio")


# --- 3. LAMBDAS ---
# Son funciones "exprés" de una sola línea y sin nombre, ideales para tareas simples.
multiplicar_por_dos = lambda x: x * 2
print("Lambda:", multiplicar_por_dos(7))  # Imprime 14

# Se usan mucho junto a funciones como map() o filter()
numeros = [1, 2, 3, 4]
pares = list(filter(lambda x: x % 2 == 0, numeros))


# --- 4. DECORADORES ---
# Es una función que envuelve a otra para agregarle algo antes o después,
# sin tener que modificar el código de la función original.
def avisar_ejecucion(funcion):
    def envoltura():
        print("--- A punto de ejecutar la función ---")
        funcion()
        print("--- Función terminada ---")
    return envoltura

@avisar_ejecucion  # Con este '@' le aplicamos el decorador
def tarea_importante():
    print("Procesando datos...")

tarea_importante()


# --- 5. GENERADORES ---
# A diferencia de una función normal que devuelve todo de golpe con 'return',
# un generador entrega un dato a la vez usando 'yield' y pausa su ejecución.
# Esto ahorra mucha memoria cuando manejas miles de datos (como archivos de logs).
def contar_hasta(maximo):
    numero = 1
    while numero <= maximo:
        yield numero  # Entrega este número y espera a que le pidan el siguiente
        numero += 1

for n in contar_hasta(3):
    print("Generador entregó:", n)