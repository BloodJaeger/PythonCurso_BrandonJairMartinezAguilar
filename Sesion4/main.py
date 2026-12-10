from dataclasses import dataclass
from dependency_injector import containers, providers

class Producto:
    """ Clase producto: Almacena nombre y precio de un articulo """

    def __init__(self, nombre: str, precio: float):
        self.nombre = nombre
        self.precio = precio

    @property
    def precio(self) -> float:
        """Getter : permite acceder a .precio"""
        return self._precio

    @precio.setter
    def precio(self, precioNuevo: float):
        """Setter: asigna el valor de precio"""
        if precioNuevo <= 0:
            raise ValueError("El precio debe ser mayor a cero")
        self._precio = precioNuevo

    def __str__(self) -> str:
        """Convierte a str"""
        return f"Producto: {self.nombre} | {self.precio}"

    
# Gettter & Setter
productoRandom = Producto("Telefono",29999.999)
print(f"Producto: {productoRandom.nombre} con un costo de {productoRandom.precio} pesos" )
productoRandom.nombre = "Laptop"
productoRandom.precio = 17500.50
print(f"Producto: {productoRandom.nombre} con un costo de {productoRandom.precio} pesos" )


# Metodos Magicos

print(f"Metodo magico: {productoRandom}" )


print("================================================================\n\n")

# Herencia Mixin

class LogsMixin:
    def log_data(self, message: str):
        print(f"Ejecucucion de un serviciob - {message}")

class Cliente(LogsMixin):
    def ejecutar_Proceso(self):
        datos = 50*99
        self.log_data("Desde cliente")

class Provedor(LogsMixin):
    def ejecutar_venta(self):
        datos = 50*99
        self.log_data("Desde provedor")

clienteA = Cliente()
provedorB = Provedor()
provedorB.ejecutar_venta()
clienteA.ejecutar_Proceso()


print("\n\n================================================================\n\n")

class Motor:
    def __init__(self, tipo: str):
        self.tipo = tipo

class Rueda:
    def __init__(self, tamano: int):
        self.tamano = tamano

class Coche:
    def __init__(self, motor: Motor, ruedas: list[Rueda]):
        self.motor = motor
        self.ruedas = ruedas

    def Encender(self, signal: bool):
        if signal == True:
            print("Encender el coche")
        else:
            print("Apagar el coche")

lista_ruedas = [Rueda(15), Rueda(16), Rueda(17), Rueda(18)]
motor = Motor("V6")
carro = Coche(motor, lista_ruedas)
carro.Encender(True)



# Data Class

@dataclass
class ProductoDto:
    nombre: str
    precio: float

productoDto2 = ProductoDto("Raton", 555.99)
print(f"Producto dataclass: {productoDto2.nombre} con un precio de ${productoDto2.precio}")

# Patrones de diseño

#Singellton
class Singelton:
    _instancia = None

    def __new__(cls, *args, **kwargs):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia

obj1 = Singelton()
obj2 = Singelton()

print(obj1 is obj2)

#=============================================
#               Ejemplo de Decorator
#=============================================

class Notificador:
    def enviar(self, mensaje):
        return f"Enviando: {mensaje}"


class NotificadorEmail:
    def __init__(self, notificador):
        self.notificador = notificador

    def enviar(self, mensaje):
        resultado = self.notificador.enviar(mensaje)
        return f"{resultado} por Email"


class NotificadorSMS:
    def __init__(self, notificador):
        self.notificador = notificador

    def enviar(self, mensaje):
        resultado = self.notificador.enviar(mensaje)
        return f"{resultado} y SMS"


notificador = NotificadorSMS(NotificadorEmail(Notificador()))
print(notificador.enviar("Pedido confirmado"))


#=============================================
#                 SESSION 5
#           Inyeccion de dependencias
#=============================================


#Contenedor manual
class Contenedor:
    def __init__(self):
        self._registro = {}

    def registrar(self, nombre: str, proveedor):
        self._registro[nombre] = proveedor

    def resuelve(self, nombre):
        self._registro[nombre]()



# Instancia
service = ServicioOrden(Logger())
contenedor = Contenedor()
contenedor._registrar("logger", Logger())
contenedor._registrar("service", lambda: ServicioOrden(contenedor.resuelve("logger")))


loggerInyecta = contenedor.resuelve("logger")
serviceInyectado = contenedor.resuelve("service")
serviceInyectado2 = contenedor.resuelve("service")
serviceInyectado3 = contenedor.resuelve("service")

#=========================


class Logger:
    def info(self, mgs):
        print(f"[INFO] -- {mgs}")


class Repositorio:
    def guardar(self, data):
        print(f"Imprimiendo datos -- {data}")


class ServicioOrden:
    def __init__(self, logger, repo):
        self.logger = logger
        self.repo = repo
    
    def procesar(self):
        self.logger.info("Procesando Orden...")
        self.repo.guardar("Guardando...")

class Container(containers.DeclarativeContainer):
    logger = providers.Singleton(Logger)
    repo = providers.Factory(Repositorio)
    service_orden = providers.Factory(ServicioOrden, repo=repo, logger=logger)

#Instancia
container_inyector = Container()
servicio_orden_inyectado = container_inyector.service_orden()
servicio_orden_inyectado.procesar()

