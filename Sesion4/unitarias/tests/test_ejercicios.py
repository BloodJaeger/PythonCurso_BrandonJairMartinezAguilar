import pytest
from Sesion4.unitarias.src.ejercicios import Calculadora
 
@pytest.fixture
def calc():
    return Calculadora()
 
def test_sumar(calc):
    assert calc.sumar(3, 5) == 8

#=======================================
#           EJERCICIOS CLASE
#=======================================

def test_restar(calc):
    assert calc.restar(10, 4) == 6
    assert calc.restar(3, 5) == -2


def test_multiplicar(calc):
    assert calc.multiplicar(4, 5) == 20
    assert calc.multiplicar(7, 0) == 0


def test_dividir(calc):
    assert calc.dividir(10, 2) == 5.0
    assert calc.dividir(7, 2) == 3.5


def test_dividir_por_cero(calc):
    with pytest.raises(ValueError, match="No se puede dividir entre cero"):
        calc.dividir(10, 0)