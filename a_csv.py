# Importa herramientas para trabajar con archivos CSV
import csv

# Permite recibir argumentos desde la terminal
import sys

# Permite leer archivos XML
import xml.etree.ElementTree as ET

# Define los archivos de entrada y salida
entrada = sys.argv[1] if len(sys.argv) > 1 else "resultados.xml"
salida = sys.argv[2] if len(sys.argv) > 2 else "informe_pruebas.csv"

# Guarda los resultados de las pruebas
filas = []

# Recorre cada prueba del archivo XML
for caso in ET.parse(entrada).getroot().iter("testcase"):

    # Verifica si la prueba fallo o tuvo un error
    if caso.find("failure") is not None or caso.find("error") is not None:
        estado = "FALLÓ"

    # Verifica si la prueba fue omitida
    elif caso.find("skipped") is not None:
        estado = "OMITIDA"

    # Si no presenta errores la prueba fue exitosa
    else:
        estado = "PASÓ"

    # Obtiene el nombre del archivo de pruebas
    archivo = caso.get("classname", "").replace(".", "/")

    # Guarda los datos de cada prueba
    filas.append([archivo, caso.get("name"), estado, round(float(caso.get("time", 0)), 3)])

# Crea el archivo CSV con los resultados
with open(salida, "w", newline="", encoding="utf-8-sig") as f:

    # Configura el separador de columnas
    escritor = csv.writer(f, delimiter=";")

    # Escribe los encabezados del informe
    escritor.writerow(["Archivo de pruebas", "Prueba", "Resultado", "Segundos"])

    # Agrega los resultados de las pruebas
    escritor.writerows(filas)

# Cuenta el total de pruebas y las que pasaron
total = len(filas)
paso = sum(1 for fila in filas if fila[2] == "PASÓ")

# Muestra un resumen de los resultados en la terminal
print(f"{total} pruebas: {paso} pasaron, {total - paso} no pasaron. Informe: {salida}")