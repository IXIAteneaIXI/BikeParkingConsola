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
    if not os.path.exists(ruta):
        return []

    filas = []
    with open(ruta, "r", encoding=CSV_ENCODING_LECTURA, newline="") as archivo:
        lector = csv.reader(archivo, delimiter=CSV_DELIMITER)
        cabecera = next(lector, None)
        if not cabecera:
            return []

        for fila in lector:
            if len(fila) != len(cabecera):
                continue
            filas.append(dict(zip(cabecera, fila)))

    return filas


def escribir_csv_dic(ruta, filas, campos):
    carpeta = os.path.dirname(ruta)
    if carpeta and not os.path.exists(carpeta):
        os.makedirs(carpeta, exist_ok=True)

    with open(ruta, "w", encoding=CSV_ENCODING, newline="") as archivo:
        writer = csv.DictWriter(
            archivo,
            fieldnames=campos,
            delimiter=CSV_DELIMITER,
        )
        writer.writeheader()
        for fila in filas:
            writer.writerow(fila)

def asegurar_csvs():
    archivos = [
        (USUARIOS_PATH, USUARIOS_CAMPOS),
        (BICIS_PATH, BICIS_CAMPOS),
        (REGISTROS_PATH, REGISTROS_CAMPOS),
    ]
    for ruta, campos in archivos:
        if not os.path.exists(ruta):
            escribir_csv_dic(ruta, [], campos)
