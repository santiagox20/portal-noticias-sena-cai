# Importa pytest para realizar las pruebas
import pytest

# Importa la funcion que clasifica las notas
from notas import clasificar_nota


# Prueba diferentes notas y sus resultados
@pytest.mark.parametrize(
    "nota, esperado",
    [
        (0.0, "No aprobado"),
        (2.9, "No aprobado"),
        (3.0, "Aprobado"),
        (4.5, "Aprobado"),
        (5.0, "Aprobado"),
    ],
)
def test_clasificar_nota(nota, esperado):

    # Comprueba que la clasificacion sea correcta
    assert clasificar_nota(nota) == esperado


# Prueba notas que estan fuera del rango permitido
@pytest.mark.parametrize("nota", [-0.1, 5.1])
def test_nota_fuera_de_rango(nota):

    # Comprueba que se genere un error
    with pytest.raises(ValueError):
        clasificar_nota(nota)