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
    if texto is None:
        return ""
    return str(texto).strip()


def normalizar_dni(dni):
    return normalizar_texto(dni).upper()


def normalizar_email(email):
    return normalizar_texto(email).lower()


# ---------------------------------------------------------------------------
# Campos y formatos
# ---------------------------------------------------------------------------

def campo_no_vacio(valor):
    return normalizar_texto(valor) != ""


def es_dni_valido(dni):
    dni_norm = normalizar_dni(dni)
    if len(dni_norm) != 9:
        return False

    numeros = dni_norm[:8]
    letra = dni_norm[8]
    return (
        numeros.isascii()
        and numeros.isdigit()
        and letra.isascii()
        and letra.isalpha()
    )


def es_email_valido(email):
    email_norm = normalizar_email(email)
    if not email_norm or " " in email_norm:
        return False
    if email_norm.count("@") != 1:
        return False

    usuario, dominio = email_norm.split("@")
    if not usuario or not dominio:
        return False
    if "." not in dominio:
        return False

    for parte in dominio.split("."):
        if not parte:
            return False

    return True


# ---------------------------------------------------------------------------
# Unicidad
# ---------------------------------------------------------------------------

def es_dni_unico(dni, usuarios):
    dni_norm = normalizar_dni(dni)
    for usuario in usuarios:
        if normalizar_dni(usuario.get("dni", "")) == dni_norm:
            return False
    return True


def es_email_unico(email, usuarios):
    email_norm = normalizar_email(email)
    for usuario in usuarios:
        if normalizar_email(usuario.get("email", "")) == email_norm:
            return False
    return True


def es_serie_unica(serie, bicis):
    serie_norm = normalizar_texto(serie)
    for bici in bicis:
        if normalizar_texto(bici.get("serie_cuadro", "")) == serie_norm:
            return False
    return True


# ---------------------------------------------------------------------------
# Existencia
# ---------------------------------------------------------------------------

def buscar_usuario(dni, usuarios):
    dni_norm = normalizar_dni(dni)
    for usuario in usuarios:
        if normalizar_dni(usuario.get("dni", "")) == dni_norm:
            return usuario
    return None


def buscar_bici(serie, bicis):
    serie_norm = normalizar_texto(serie)
    for bici in bicis:
        if normalizar_texto(bici.get("serie_cuadro", "")) == serie_norm:
            return bici
    return None


def existe_usuario(dni, usuarios):
    return buscar_usuario(dni, usuarios) is not None


def existe_bici(serie, bicis):
    return buscar_bici(serie, bicis) is not None


def usuario_tiene_bicis(dni, bicis):
    dni_norm = normalizar_dni(dni)
    for bici in bicis:
        if normalizar_dni(bici.get("dni_usuario", "")) == dni_norm:
            return True
    return False


# ---------------------------------------------------------------------------
# Estado de las bicicletas
# ---------------------------------------------------------------------------

def ultimo_movimiento(serie, registros):
    serie_norm = normalizar_texto(serie)
    ultimo = None
    for registro in registros:
        if normalizar_texto(registro.get("serie_cuadro", "")) == serie_norm:
            ultimo = registro
    return ultimo


def bici_esta_dentro(serie, registros):
    ultimo = ultimo_movimiento(serie, registros)
    if ultimo is None:
        return False
    accion = normalizar_texto(ultimo.get("accion", "")).upper()
    return accion == ACCION_ENTRADA


def puede_entrar(serie, registros):
    return not bici_esta_dentro(serie, registros)


def puede_salir(serie, registros):
    return bici_esta_dentro(serie, registros)
