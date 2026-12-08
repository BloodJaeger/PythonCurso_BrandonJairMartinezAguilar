# ==========================================
# APUNTES DE ESTUDIO - SESIÓN 1
# Tema: Bases de Python, datos y control de flujo
# ==========================================

# --- 1. VARIABLES ---
# Sirven para guardar información con un nombre. Python detecta el tipo solo.
nombre = "Brandon"      # Texto (str)
edad = 25               # Número entero (int)
promedio = 9.5          # Número con decimales (float)
activo = True           # Verdadero o Falso (bool)


# --- 2. OPERADORES ---
# Sirven para hacer cuentas o comparar cosas.
suma = 10 + 5           # Matemáticos: +, -, *, /
residuo = 10 % 3        # El sobrante de una división (aquí da 1)
es_mayor = edad >= 18   # De comparación: == (igual), != (diferente), >, <
puede_entrar = es_mayor and activo  # Lógicos: and (y), or (o), not (no)


# --- 3. MUTABLES E INMUTABLES ---
# Inmutables: Una vez creados, NO se pueden modificar por dentro.
texto = "Hola"          # Si quieres cambiarlo, tienes que crear uno nuevo
tupla = (10, 20, 30)    # Como una lista, pero cerrada con paréntesis (no cambia)

# Mutables: SÍ se pueden modificar, agregar o quitar cosas después de crearlos.
lista = ["manzana", "pera"]
lista.append("uva")     # Agregamos un elemento

diccionario = {"curso": "Python", "modulo": 6}
diccionario["modulo"] = 7  # Cambiamos el valor de una clave


# --- 4. CONDICIONALES ---
# Sirven para que el programa tome decisiones según se cumpla una condición.
calificacion = 85

if calificacion >= 90:
    print("Excelente")
elif calificacion >= 70:
    print("Aprobado")
else:
    print("Reprobado")


# --- 5. TERNARIOS ---
# Es un 'if / else' escrito en una sola línea para decisiones rápidas.
mensaje = "Mayor de edad" if edad >= 18 else "Menor de edad"


# --- 6. BUCLES (BÁSICOS Y AVANZADOS) ---
# Sirven para repetir acciones sin escribir el mismo código muchas veces.

# Bucle 'for' básico (recorre una lista elemento por elemento)
for fruta in lista:
    print(fruta)

# Bucle 'while' (repite mientras una condición sea verdadera)
contador = 1
while contador <= 3:
    print("Vuelta:", contador)
    contador += 1

# Bucles avanzados (herramientas extra para recorrer datos más cómodo)
# enumerate(): nos da la posición (índice) y el valor al mismo tiempo
for posicion, fruta in enumerate(lista, start=1):
    print(f"{posicion}. {fruta}")

# zip(): junta dos listas para recorrerlas al mismo tiempo
nombres = ["Ana", "Luis"]
edades = [22, 24]
for n, e in zip(nombres, edades):
    print(f"{n} tiene {e} años")


# --- 7. COMPRENSIONES (List Comprehensions) ---
# Es una forma corta y elegante de crear una lista nueva a partir de otra en una línea.
numeros = [1, 2, 3, 4, 5]

# Ejemplo: Crear una lista con el doble de cada número, solo si es mayor a 2
dobles = [n * 2 for n in numeros if n > 2]
print("Resultado de comprensión:", dobles)  # Imprime [6, 8, 10]