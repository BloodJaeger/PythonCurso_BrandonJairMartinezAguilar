class Calculadora:
    
    def sumar(self, a: float, b: float):
        return a + b


#=======================================
#           EJERCICIOS CLASE
#=======================================

    def restar(self, a: float, b: float) -> float:
        return a - b

    def multiplicar(self, a: float, b: float) -> float:
        return a * b

    def dividir(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("No se puede dividir entre cero")
        return a / b