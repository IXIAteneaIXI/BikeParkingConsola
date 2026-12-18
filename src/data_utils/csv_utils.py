# PLANTILLA DE src/data_utils/csv_utils.py
#
# Aquí vas a implementar la lectura, la escritura y la creación de los CSV.
# NO escribas docstrings en este archivo: los redactarás en la Fase 3.
# Usa siempre el módulo estándar csv: no separes las líneas con split(","),
# porque un campo puede contener comas o comillas.

import csv
import os

# Estas rutas se importan al nivel del módulo para que estén disponibles como
# nombres del propio módulo (csv_utils.USUARIOS_PATH, etc.).
from config import (
    BICIS_CAMPOS,
    BICIS_PATH,
    CSV_DELIMITER,
    CSV_ENCODING,
    CSV_ENCODING_LECTURA,
    REGISTROS_CAMPOS,
    REGISTROS_PATH,
    USUARIOS_CAMPOS,
    USUARIOS_PATH,
)


def leer_csv_dic(ruta):
    # TODO: lee un CSV con cabecera y devuelve una lista de diccionarios.
    # Pasos:
    # 1. Si el archivo no existe (os.path.exists), devuelve [].
    # 2. Abre el archivo en modo lectura con encoding=CSV_ENCODING_LECTURA y
    #    newline="".
    # 3. Crea un lector con csv.reader(archivo, delimiter=CSV_DELIMITER).
    # 4. Lee la primera fila como cabecera con next(lector, None).
    #    Si no hay cabecera (archivo vacío), devuelve [].
    # 5. Recorre las filas restantes con un bucle for.
    #    Si una fila no tiene el mismo número de columnas que la cabecera,
    #    ignórala con continue.
    # 6. Para cada fila válida, crea un diccionario donde las claves son los
    #    nombres de la cabecera y los valores son las columnas de esa fila.
    #    Añade el diccionario a la lista de resultados.
    # 7. Devuelve la lista de diccionarios. Si solo había cabecera, la lista
    #    estará vacía.
    pass


def escribir_csv_dic(ruta, filas, campos):
    # TODO: crea o sobrescribe un CSV con una cabecera y las filas recibidas.
    # Pasos:
    # 1. Obtén la carpeta del archivo con os.path.dirname(ruta).
    #    Si la variable carpeta no está vacía y no existe la carpeta, créala con os.makedirs().
    # 2. Abre el archivo en modo escritura ("w") con encoding=CSV_ENCODING y
    #    newline="". Este modo sobrescribe el contenido anterior.
    # 3. Crea un escritor con csv.DictWriter(archivo, fieldnames=campos,
    #    delimiter=CSV_DELIMITER). El orden de "campos" es el orden de las
    #    columnas.
    # 4. Escribe la cabecera con writer.writeheader().
    # 5. Recorre "filas" con un bucle for y escribe cada una con
    #    writer.writerow(fila).
    # 6. Si "filas" está vacía, el archivo debe quedar solo con la cabecera.
    # 7. Esta función no devuelve nada.
    pass


def asegurar_csvs():
    # TODO: crea los tres CSV con sus cabeceras solo si no existen.
    # Pasos:
    # 1. Prepara una lista con tres parejas (ruta, campos):
    #    - (USUARIOS_PATH, USUARIOS_CAMPOS)
    #    - (BICIS_PATH, BICIS_CAMPOS)
    #    - (REGISTROS_PATH, REGISTROS_CAMPOS)
    #    Usa estos nombres tal como se importan en este módulo.
    # 2. Recorre la lista con un bucle for.
    # 3. Si el archivo no existe (os.path.exists), créalo llamando a
    #    escribir_csv_dic(ruta, [], campos).
    # 4. Si el archivo ya existe, no lo abras en modo escritura: sus datos no
    #    se deben borrar ni reemplazar.
    # 5. Esta función no devuelve nada.
    pass
