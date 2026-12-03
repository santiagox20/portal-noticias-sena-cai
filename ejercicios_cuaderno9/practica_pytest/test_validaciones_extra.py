# Importa pytest para realizar las pruebas
import pytest

# Importa la funcion que valida celulares colombianos
from validaciones import es_celular_colombiano


# Prueba diferentes numeros para comprobar su validez
@pytest.mark.parametrize(
    "numero, esperado",
    [
        ("3999999999", True),
        ("3000000000", True),
        ("", False),
        ("300 123 4567", False),
        ("+573001234567", False),
    ],
)
def test_celular_casos_adicionales(numero, esperado):

    # Comprueba que el resultado sea el esperado
    assert es_celular_colombiano(numero) == esperado