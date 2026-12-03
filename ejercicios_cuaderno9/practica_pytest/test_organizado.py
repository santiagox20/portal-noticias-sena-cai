# Importa pytest para realizar las pruebas
import pytest


# Omite la prueba porque falta crear la funcion de IVA
@pytest.mark.skip(reason="Falta escribir la funcion de IVA")
def test_iva_pendiente():
    assert False