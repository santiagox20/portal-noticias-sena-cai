# Verifica si un año es bisiesto
def es_bisiesto(anio):

    # Comprueba las condiciones para saber si el año es bisiesto
    return anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0)