from datetime import datetime
from functools import wraps
import time


# Decorador personalizado estilo logs de servidor
def log_servidor(funcion):
    @wraps(funcion)
    def funcion_modificada(*args, **kwargs):
        
        hora_inicio = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        print(f"[{hora_inicio}] Antes de ejecutar la funcion")

        
        resultado = funcion(*args, **kwargs)
        duracion = time.perf_counter() 
        
        hora_fin = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        print(f"[{hora_fin}] Despues de ejecutar la funcion")
        print(f"Tiempo de ejecucion: {duracion:.6f}  segundos")

        return resultado

    return funcion_modificada



@log_servidor
def conectar_base_datos(servidor):
    time.sleep(1)  
    return f"Conectado exitosamente a {servidor}"


@log_servidor
def procesar_datos(cantidad):
    total = sum(range(cantidad))
    return total



estado = conectar_base_datos("DB-Produccion-01")
print(f"Respuesta: {estado}\n")

suma = procesar_datos(500_000)
print(f"Total procesado: {suma}")