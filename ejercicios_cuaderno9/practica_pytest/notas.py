# Clasifica una nota segun su valor
def clasificar_nota(nota):

    # Verifica que la nota este entre 0 y 5
    if not 0 <= nota <= 5:
        raise ValueError("La nota debe estar entre 0.0 y 5.0.")

    # Comprueba si la nota es suficiente para aprobar
    if nota >= 3.0:
        return "Aprobado"

    # Devuelve el resultado si no alcanza la nota minima
    return "No aprobado"