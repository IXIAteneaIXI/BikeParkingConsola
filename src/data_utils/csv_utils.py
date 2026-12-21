# PLANTILLA DE src/data_utils/csv_utils.py
#
# Aquí vas a implementar la lectura, la escritura y la creación de los CSV.
# NO escribas docstrings en este archivo: los redactarás en la Fase 3.
# Usa siempre el módulo estándar csv: no separes las líneas con split(","),
# porque un campo puede contener comas o comillas.
'''Utilidades para la lectura, escritura y creación de ficheros CSV.
Centraliza las operaciones sobre los archivos CSV del proyecto BikeParking (usuarios, bicicletas y registros) utilizando el módulo estándar csv y la
configuración definida en config.py'''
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
    '''Recibe la ruta de un CSV y devuelve una lista de diccionarios, uno por cada fila del CSV. Cada diccionario tiene como claves los nombres de 
    columnas y como valores los datos de esa fila. Si el fichero no existe o está vacío, devuelve una lista vacía.'''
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
    '''Recibe la ruta de un CSV, una lista de diccionarios y una lista de nombres de columnas. Escribe el CSV con esas filas y columnas. 
    Si la carpeta que contiene el archivo no existe, la crea'''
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
    '''Comprueba si los tres CSV del proyecto existen y, si no existen, los crea vacíos con la cabecera correspondiente'''
    archivos = [
        (USUARIOS_PATH, USUARIOS_CAMPOS),
        (BICIS_PATH, BICIS_CAMPOS),
        (REGISTROS_PATH, REGISTROS_CAMPOS),
    ]
    for ruta, campos in archivos:
        if not os.path.exists(ruta):
            escribir_csv_dic(ruta, [], campos)
