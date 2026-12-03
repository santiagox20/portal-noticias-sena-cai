# Importa pytest para realizar las pruebas
import pytest

# Importa las funciones de calculo de redes
from redes import hosts_utiles, mascara_decimal


# Comprueba los valores extremos de la mascara
def test_mascara_de_los_extremos():
    assert mascara_decimal(0) == "0.0.0.0"
    assert mascara_decimal(32) == "255.255.255.255"


# Prueba diferentes prefijos para calcular los hosts disponibles
@pytest.mark.parametrize(
    "prefijo, esperados",
    [(24, 254), (26, 62), (27, 30), (29, 6), (30, 2)],
    ids=["red /24", "red /26", "red /27", "red /29", "enlace /30"],
)
def test_hosts_utiles(prefijo, esperados):

    # Comprueba que la cantidad de hosts sea correcta
    assert hosts_utiles(prefijo) == esperados