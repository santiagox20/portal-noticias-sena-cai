# Clase para manejar los productos del carrito
class Carrito:

    # Inicializa el carrito vacio
    def __init__(self):
        self.items = {}

    # Agrega un producto con su precio y cantidad
    def agregar(self, nombre, precio, cantidad=1):

        # Verifica que la cantidad sea mayor que cero
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero.")

        # Obtiene la cantidad actual del producto
        _, actual = self.items.get(nombre, (precio, 0))

        # Guarda el producto con la nueva cantidad
        self.items[nombre] = (precio, actual + cantidad)

    # Elimina un producto del carrito
    def quitar(self, nombre):
        self.items.pop(nombre, None)

    # Calcula el valor total de los productos
    def total(self):
        return sum(precio * cantidad for precio, cantidad in self.items.values())

    # Cuenta las unidades de todos los productos
    def unidades(self):
        return sum(cantidad for _, cantidad in self.items.values())