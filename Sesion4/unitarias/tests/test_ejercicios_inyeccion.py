import pytest
from unittest.mock import MagicMock
from Sesion4.unitarias.src.ejercicios_inyeccion import (
    Logger,
    Repositorio,
    ServicioOrden,
    Container,
)


@pytest.fixture
def container():
    return Container()


def test_logger_info(capsys):
    logger = Logger()
    logger.info("Mensaje de prueba")
    captured = capsys.readouterr()
    assert captured.out.strip() == "[INFO] -- Mensaje de prueba"


def test_repositorio_guardar(capsys):
    repo = Repositorio()
    repo.guardar("Orden #101")
    captured = capsys.readouterr()
    assert captured.out.strip() == "Imprimiendo datos -- Orden #101"


def test_container_singleton_y_factory(container):
    # Logger debe ser Singleton (misma instancia)
    logger1 = container.logger()
    logger2 = container.logger()
    assert logger1 is logger2

    # Repositorio y ServicioOrden deben ser Factory (instancias distintas)
    repo1 = container.repo()
    repo2 = container.repo()
    assert repo1 is not repo2

    servicio1 = container.service_orden()
    servicio2 = container.service_orden()
    assert servicio1 is not servicio2


def test_servicio_orden_con_container_real(container, capsys):
    servicio = container.service_orden()
    servicio.procesar()

    captured = capsys.readouterr()
    assert "[INFO] -- Procesando Orden..." in captured.out
    assert "Imprimiendo datos -- Guardando..." in captured.out


def test_servicio_orden_con_mocks_y_override(container):
    # Creamos mocks para aislar ServicioOrden de sus dependencias reales
    mock_logger = MagicMock(spec=Logger)
    mock_repo = MagicMock(spec=Repositorio)

    # Sobrescribimos los providers del contenedor temporalmente
    with container.logger.override(mock_logger), container.repo.override(mock_repo):
        servicio = container.service_orden()
        servicio.procesar()

    # Verificamos que se llamaron los métodos exactos con los argumentos esperados
    mock_logger.info.assert_called_once_with("Procesando Orden...")
    mock_repo.guardar.assert_called_once_with("Guardando...")