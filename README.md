#  🚲 BikeParking

Aplicación de consola en Python para gestionar un aparcamiento de bicicletas mediante archivos CSV. Permite registrar usuarios, dar de alta y baja bicicletas, y controlar los movimientos de entrada (`IN`) y salida (`OUT`) manteniendo el historial de registros.

## Requisitos

- Python
- `uv`

## Preparación del entorno

Abre una terminal en la raíz del proyecto y ejecuta:

uv sync
Con esta preparación se crea automaticamente el .venv -> este no debe subirse a Git

## Como ejecutar la aplicación

uv run python .\src\main.py

## Como ejecutar los test:
uv run python -m pytest -v

## Estructura del proyecto:
- src: incluye main.py, config.oy y el paquete data_utils (este incluye csv_utils.py y validators.py)
- data: archivos csv
- test: test automatizados facilitados
- docs: documentación técnica en formato HTML generada a partir de pydoc

