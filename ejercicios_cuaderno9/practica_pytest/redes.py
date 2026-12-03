# Convierte un prefijo de red en una mascara decimal
def mascara_decimal(prefijo):

    # Verifica que el prefijo este entre 0 y 32
    if not 0 <= prefijo <= 32:
        raise ValueError("El prefijo debe estar entre 0 y 32.")

    # Genera los bits de la mascara de red
    bits = "1" * prefijo + "0" * (32 - prefijo)

    # Convierte los bits en una direccion decimal
    return ".".join(str(int(bits[i:i + 8], 2)) for i in range(0, 32, 8))


# Calcula la cantidad de hosts utiles de una red
def hosts_utiles(prefijo):

    # Verifica que el prefijo este entre 8 y 30
    if not 8 <= prefijo <= 30:
        raise ValueError("Para esta calculadora el prefijo debe estar entre 8 y 30.")

    # Calcula y devuelve la cantidad de hosts disponibles
    return 2 ** (32 - prefijo) - 2