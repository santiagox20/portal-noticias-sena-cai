import pytest
from descuentos import aplicar_descuento

def test_descuento_del_10_por_ciento():
    assert aplicar_descuento(100000, 10) == 90000

# Ejercicio 1.1: descuento del 25% a 80.000
def test_descuento_del_25_por_ciento():
    precio_base = 80000
    porcentaje = 25
    resultado = aplicar_descuento(precio_base, porcentaje)
    assert resultado == 60000

def test_sin_descuento_deja_el_precio_igual():
    assert aplicar_descuento(50000, 0) == 50000

def test_descuento_total_deja_el_precio_en_cero():
    assert aplicar_descuento(50000, 100) == 0

# Ejercicio 2.1: precio en cero
def test_precio_cero_da_cero():
    assert aplicar_descuento(0, 50) == 0

# Ejercicio 2.2: error y mensaje cuando el precio es negativo
def test_mensaje_de_precio_negativo():
    with pytest.raises(ValueError, match="negativo"):
        aplicar_descuento(-500, 10)

def test_porcentaje_mayor_a_100_es_rechazado():
    with pytest.raises(ValueError, match="entre 0 y 100"):
        aplicar_descuento(50000, 150)