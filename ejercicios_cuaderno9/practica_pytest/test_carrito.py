# Importa pytest para realizar las pruebas
import pytest


# Verifica que un carrito nuevo este vacio
def test_carrito_nuevo_esta_vacio(carrito_vacio):
    assert carrito_vacio.total() == 0
    assert carrito_vacio.unidades() == 0


# Comprueba el total de un carrito con dos productos
def test_total_con_dos_productos(carrito_con_dos_productos):
    assert carrito_con_dos_productos.total() == 215000


# Verifica el total de un carrito con 10 productos
def test_carrito_grande_tiene_el_total_esperado(carrito_vacio):

    # Agrega 10 articulos con precios diferentes
    for numero in range(1, 11):
        carrito_vacio.agregar(f"Articulo {numero}", 1000 * numero, 1)

    # Comprueba la cantidad y el valor total
    assert carrito_vacio.unidades() == 10
    assert carrito_vacio.total() == 55000


# Comprueba el total usando la nueva fixture
def test_total_del_carrito_con_un_producto(carrito_con_descuento_pendiente):
    assert carrito_con_descuento_pendiente.total() == 80000