# Importa pytest para realizar las pruebas
import pytest

# Importa la clase del carrito
from carrito import Carrito


# Crea un carrito vacio para las pruebas
@pytest.fixture
def carrito_vacio():
    return Carrito()


# Crea un carrito con dos productos
@pytest.fixture
def carrito_con_dos_productos():
    carrito = Carrito()
    carrito.agregar("Concentrado", 100000, 2)
    carrito.agregar("Pelota", 15000, 1)
    return carrito


# Crea un carrito con un producto de 80000
@pytest.fixture
def carrito_con_descuento_pendiente():
    carrito = Carrito()
    carrito.agregar("Audifonos", 80000, 1)
    return carrito