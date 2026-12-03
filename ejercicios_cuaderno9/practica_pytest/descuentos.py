# Calcula el precio con el descuento aplicado
def aplicar_descuento(precio, porcentaje):

    # Verifica que el precio no sea negativo
    if precio < 0:
        raise ValueError("El precio no puede ser negativo.")

    # Verifica que el descuento este entre 0 y 100
    if not 0 <= porcentaje <= 100:
        raise ValueError("El porcentaje debe estar entre 0 y 100.")

    # Calcula el descuento y devuelve el precio final con dos decimales
    return round(precio * (1 - porcentaje / 100), 2)