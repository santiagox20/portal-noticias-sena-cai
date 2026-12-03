# Verifica si el correo tiene un formato valido
def es_correo_valido(texto):

    # Comprueba que tenga un solo arroba
    if texto.count("@") != 1:
        return False

    # Separa el usuario y el dominio del correo
    usuario, dominio = texto.split("@")

    # Verifica que los datos del correo sean correctos
    return bool(usuario) and "." in dominio and not dominio.startswith(".") and not dominio.endswith(".")


# Verifica si el numero es un celular colombiano valido
def es_celular_colombiano(texto):

    # Comprueba que tenga 10 digitos y comience por 3
    return len(texto) == 10 and texto.isdigit() and texto.startswith("3")