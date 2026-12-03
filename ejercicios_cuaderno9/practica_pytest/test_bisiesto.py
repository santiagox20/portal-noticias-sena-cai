# Importa pytest para realizar las pruebas
import pytest

# Importa la funcion que verifica los años bisiestos
from ejercicios_cuaderno9.practica_pytest.bienesto import es_bisiesto


# Prueba diferentes años para comprobar si son bisiestos
@pytest.mark.parametrize(
    "anio, esperado",
    [(2000, True), (1900, False), (2024, True), (2023, False), (2100, False)],
)
def test_es_bisiesto(anio, esperado):

    # Comprueba que el resultado sea el esperado
    assert es_bisiesto(anio) == esperado 