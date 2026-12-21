# Configuración común del proyecto BikeParking.
#
# Este archivo ya está completo: reúne las rutas de los CSV y las constantes
# que comparten los demás módulos. No necesitas modificarlo.
# NO escribas docstrings aquí: los redactarás en la Fase 3.
'''define rutas y constantes compartidas por los módulos del proyecto BikeParking, como las rutas de los ficheros CSV y los nombres de sus columnas'''
from pathlib import Path

# Carpeta raíz del proyecto: la carpeta que contiene src/ y data/.
BASE_DIR = Path(__file__).resolve().parent.parent

# Carpeta donde se guardan los datos del proyecto.
DATA_DIR = BASE_DIR / "data"

# Rutas de los tres ficheros de datos.
USUARIOS_PATH = str(DATA_DIR / "usuarios.csv")
BICIS_PATH = str(DATA_DIR / "bicis.csv")
REGISTROS_PATH = str(DATA_DIR / "registros.csv")

# Columnas de cada CSV, en el mismo orden en el que aparecen en la cabecera.
USUARIOS_CAMPOS = ["dni", "nombre", "email"]
BICIS_CAMPOS = ["serie_cuadro", "dni_usuario", "marca", "modelo"]
REGISTROS_CAMPOS = ["timestamp", "accion", "serie_cuadro", "dni_usuario"]

# Forma en la que se escriben los CSV.
CSV_DELIMITER = ","
CSV_ENCODING = "utf-8"

# Forma en la que se leen los CSV. "utf-8-sig" acepta archivos con y sin BOM:
# algunos editores de Windows añaden ese BOM al guardar.
CSV_ENCODING_LECTURA = "utf-8-sig"

# Acciones que se guardan en la columna "accion" de registros.csv.
ACCION_ENTRADA = "IN"
ACCION_SALIDA = "OUT"

# Formato de la columna "timestamp" de registros.csv.
FORMATO_TIMESTAMP = "%Y-%m-%d %H:%M:%S"
