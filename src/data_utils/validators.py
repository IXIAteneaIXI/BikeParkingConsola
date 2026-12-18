# PLANTILLA DE src/data_utils/validators.py
#
# Aquí vas a escribir funciones pequeñas de validación y normalización.
# Cada función responde a una sola pregunta sobre un dato.
# NO escribas docstrings en este archivo: los redactarás en la Fase 3.
# Estas funciones reciben listas de diccionarios y NO leen ni escriben ficheros.

from config import ACCION_ENTRADA


# ---------------------------------------------------------------------------
# Normalización de textos
# ---------------------------------------------------------------------------

def normalizar_texto(texto):
    # TODO: quita los espacios del principio y del final de un texto.
    # - Si "texto" es None, trátalo como cadena vacía.
    # - Convierte el valor a texto con str() y quita los espacios con .strip().
    # - Devuelve el texto resultante.
    pass


def normalizar_dni(dni):
    # TODO: devuelve el DNI sin espacios sobrantes y en mayúsculas.
    # - Reutiliza normalizar_texto() y añade .upper().
    pass


def normalizar_email(email):
    # TODO: devuelve el email sin espacios sobrantes y en minúsculas.
    # - Reutiliza normalizar_texto() y añade .lower().
    pass


# ---------------------------------------------------------------------------
# Campos y formatos
# ---------------------------------------------------------------------------

def campo_no_vacio(valor):
    # TODO: indica si un campo tiene algún carácter distinto de un espacio.
    # - Normaliza el valor con normalizar_texto().
    # - Devuelve True si el resultado no es "".
    # - Devuelve False si el valor es "" o solo contiene espacios.
    pass


def es_dni_valido(dni):
    # TODO: comprueba el formato de un DNI: 8 dígitos y una letra final.
    # Pasos:
    # 1. Normaliza el DNI con normalizar_dni() (así se acepta la letra en
    #    minúscula).
    # 2. Si el texto no tiene exactamente 9 caracteres, devuelve False.
    # 3. Separa los 8 primeros caracteres (números) y el último (letra).
    # 4. Los 8 primeros deben ser dígitos y ASCII: usa .isascii() y .isdigit().
    # 5. El último debe ser una letra ASCII: usa .isascii() y .isalpha().
    # 6. Si se cumplen todas las condiciones, devuelve True.
    # No hace falta calcular la letra a partir del número.
    pass


def es_email_valido(email):
    # TODO: comprueba un formato básico de correo electrónico.
    # Pasos:
    # 1. Normaliza el email con normalizar_email().
    # 2. Devuelve False si está vacío o si contiene algún espacio.
    # 3. Debe tener exactamente una "@": usa email.count("@").
    # 4. Separa la parte anterior y la posterior a la "@" con .split("@").
    #    Ninguna de las dos puede quedar vacía.
    # 5. La parte posterior (el dominio) debe contener al menos un punto.
    # 6. Divide el dominio por "." y comprueba que ninguna de sus partes queda
    #    vacía: así se rechazan casos como "ana@.com" o "ana@dominio.".
    # 7. Si todo es correcto, devuelve True.
    pass


# ---------------------------------------------------------------------------
# Unicidad
# ---------------------------------------------------------------------------

def es_dni_unico(dni, usuarios):
    # TODO: indica si ningún usuario de la lista tiene ese DNI.
    # - Normaliza el DNI buscado con normalizar_dni().
    # - Recorre "usuarios" con un bucle for y compara el campo "dni" de cada
    #   usuario (usa usuario.get("dni", "")) de la misma forma normalizada.
    # - Devuelve False en cuanto encuentres uno igual.
    # - Devuelve True si terminas el bucle sin encontrarlo.
    pass


def es_email_unico(email, usuarios):
    # TODO: indica si ningún usuario de la lista tiene ese email.
    # - Igual que es_dni_unico(), pero normalizando con normalizar_email():
    #   la comparación no distingue mayúsculas de minúsculas ni espacios
    #   sobrantes.
    # - Usa usuario.get("email", "").
    pass


def es_serie_unica(serie, bicis):
    # TODO: indica si ninguna bicicleta de la lista tiene ese número de serie.
    # - Normaliza la serie buscada con normalizar_texto().
    # - Recorre "bicis" con un bucle for y compara con normalizar_texto() el
    #   campo bici.get("serie_cuadro", "").
    # - Devuelve False si encuentras una igual y True si no hay ninguna.
    pass


# ---------------------------------------------------------------------------
# Existencia
# ---------------------------------------------------------------------------

def buscar_usuario(dni, usuarios):
    # TODO: devuelve el diccionario del usuario con ese DNI.
    # - Normaliza el DNI buscado con normalizar_dni().
    # - Recorre "usuarios" y devuelve el primer diccionario cuyo "dni"
    #   normalizado coincida.
    # - Si no lo encuentras, devuelve None.
    pass


def buscar_bici(serie, bicis):
    # TODO: devuelve el diccionario de la bicicleta con ese número de serie.
    # - Normaliza la serie con normalizar_texto().
    # - Recorre "bicis" y devuelve la primera cuyo "serie_cuadro" normalizado
    #   coincida.
    # - Si no la encuentras, devuelve None.
    pass


def existe_usuario(dni, usuarios):
    # TODO: indica si hay un usuario con ese DNI.
    # - Reutiliza buscar_usuario() y compara el resultado con None.
    pass


def existe_bici(serie, bicis):
    # TODO: indica si hay una bicicleta con ese número de serie.
    # - Reutiliza buscar_bici() y compara el resultado con None.
    pass


def usuario_tiene_bicis(dni, bicis):
    # TODO: indica si el usuario tiene alguna bicicleta asociada.
    # - Normaliza el DNI con normalizar_dni().
    # - Recorre "bicis" y compara el campo bici.get("dni_usuario", "")
    #   normalizado con el DNI buscado.
    # - Devuelve True en cuanto encuentres una coincidencia.
    # - Si terminas el bucle sin coincidencias, devuelve False.
    pass


# ---------------------------------------------------------------------------
# Estado de las bicicletas
# ---------------------------------------------------------------------------

def ultimo_movimiento(serie, registros):
    # TODO: devuelve el último movimiento registrado de una bicicleta.
    # - Normaliza la serie con normalizar_texto().
    # - Prepara una variable "ultimo" con valor None.
    # - Recorre "registros" con un bucle for en orden. Cada vez que encuentres
    #   un registro con esa serie, guarda ese registro en "ultimo".
    # - Al terminar el bucle, devuelve "ultimo". Si no había movimientos,
    #   seguirá siendo None.
    # - Los movimientos se añaden al final del archivo, así que el último que
    #   aparece en la lista es el más reciente.
    pass


def bici_esta_dentro(serie, registros):
    # TODO: indica si la bicicleta está actualmente dentro del parking.
    # - Obtén el último movimiento con ultimo_movimiento().
    # - Si es None (no hay movimientos), devuelve False: la bici está fuera.
    # - Si existe, compara su campo "accion" (usa .get("accion", "")) con
    #   ACCION_ENTRADA. Normaliza el texto con normalizar_texto() y .upper()
    #   antes de comparar.
    # - Devuelve True si el último movimiento es una entrada y False en caso
    #   contrario.
    pass


def puede_entrar(serie, registros):
    # TODO: indica si la bicicleta puede registrar una entrada.
    # - Puede entrar si NO está dentro del parking.
    # - Reutiliza bici_esta_dentro() y devuelve lo contrario.
    pass


def puede_salir(serie, registros):
    # TODO: indica si la bicicleta puede registrar una salida.
    # - Puede salir solo si está dentro del parking.
    # - Reutiliza bici_esta_dentro().
    # - Una bicicleta sin movimientos no puede salir.
    pass
