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
    '''Recibe un texto y devuelve el mismo texto sin espacios al principio ni al final. Si el texto es None, devuelve una cadena vacía.'''
    if texto is None:
        return ""
    return str(texto).strip()


def normalizar_dni(dni):
    '''Recibe un DNI y devuelve el mismo DNI sin espacios al principio ni al final, y en mayúsculas. Si el DNI es None, devuelve una cadena vacía.'''
    return normalizar_texto(dni).upper()


def normalizar_email(email):
    '''Recibe un correo electrónico y devuelve el mismo correo electrónico sin espacios al principio ni al final, y en minúsculas. Si el correo electrónico es None, devuelve una cadena vacía.'''
    return normalizar_texto(email).lower()


# ---------------------------------------------------------------------------
# Campos y formatos
# ---------------------------------------------------------------------------

def campo_no_vacio(valor):
    '''Recibe un valor y devuelve True si el valor no es None ni una cadena vacía (después de normalizarlo), y False en caso contrario.'''
    return normalizar_texto(valor) != ""


def es_dni_valido(dni):
    '''Recibe un DNI y devuelve True si el DNI tiene el formato correcto (8 dígitos seguidos de una letra), y False en caso contrario.'''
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
    '''Recibe un correo electrónico y devuelve True si el correo electrónico tiene un formato válido (una sola @, 
    al menos un punto en el dominio, sin espacios), y False en caso contrario.'''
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
    '''Recibe un DNI y una lista de usuarios (cada usuario es un diccionario) y devuelve True si el DNI no está presente en la lista de usuarios, 
    False en caso contrario.'''
    dni_norm = normalizar_dni(dni)
    for usuario in usuarios:
        if normalizar_dni(usuario.get("dni", "")) == dni_norm:
            return False
    return True


def es_email_unico(email, usuarios):
    '''Recibe un correo electrónico y una lista de usuarios (cada usuario es un diccionario) y devuelve True si el correo electrónico no está presente 
    en la lista de usuarios, False en caso contrario'''
    email_norm = normalizar_email(email)
    for usuario in usuarios:
        if normalizar_email(usuario.get("email", "")) == email_norm:
            return False
    return True


def es_serie_unica(serie, bicis):
    '''Recibe un número de serie y una lista de bicicletas (cada bicicleta es un diccionario) y devuelve True si el número de serie no está presente
    en la lista de bicicletas, False en caso contrario'''
    serie_norm = normalizar_texto(serie)
    for bici in bicis:
        if normalizar_texto(bici.get("serie_cuadro", "")) == serie_norm:
            return False
    return True


# ---------------------------------------------------------------------------
# Existencia
# ---------------------------------------------------------------------------

def buscar_usuario(dni, usuarios):
    '''Recibe un DNI y una lista de usuarios (cada usuario es un diccionario) y devuelve el diccionario del usuario con ese DNI si existe,
    o None si no existe'''
    dni_norm = normalizar_dni(dni)
    for usuario in usuarios:
        if normalizar_dni(usuario.get("dni", "")) == dni_norm:
            return usuario
    return None


def buscar_bici(serie, bicis):
    '''Recibe un número de serie y una lista de bicicletas (cada bicicleta es un diccionario) y devuelve el diccionario de la bicicleta con ese número 
    de serie si existe, o None si no existe'''
    serie_norm = normalizar_texto(serie)
    for bici in bicis:
        if normalizar_texto(bici.get("serie_cuadro", "")) == serie_norm:
            return bici
    return None


def existe_usuario(dni, usuarios):
    '''Recibe un DNI y una lista de usuarios (cada usuario es un diccionario) y devuelve True si el usuario con ese DNI existe, o False si no existe'''
    return buscar_usuario(dni, usuarios) is not None


def existe_bici(serie, bicis):
    '''Recibe un número de serie y una lista de bicicletas (cada bicicleta es un diccionario) y devuelve True si la bicicleta con ese número de serie existe, o False si no existe'''
    return buscar_bici(serie, bicis) is not None


def usuario_tiene_bicis(dni, bicis):
    '''Recibe un DNI y una lista de bicicletas (cada bicicleta es un diccionario) y devuelve True si el usuario con ese DNI tiene al menos una bicicleta 
    registrada, o False si no tiene ninguna'''
    dni_norm = normalizar_dni(dni)
    for bici in bicis:
        if normalizar_dni(bici.get("dni_usuario", "")) == dni_norm:
            return True
    return False


# ---------------------------------------------------------------------------
# Estado de las bicicletas
# ---------------------------------------------------------------------------

def ultimo_movimiento(serie, registros):
    '''Recibe un número de serie y una lista de registros (cada registro es un diccionario) y devuelve el último registro de esa bicicleta si existe,
    o None si no existe'''
    serie_norm = normalizar_texto(serie)
    ultimo = None
    for registro in registros:
        if normalizar_texto(registro.get("serie_cuadro", "")) == serie_norm:
            ultimo = registro
    return ultimo


def bici_esta_dentro(serie, registros):
    '''Recibe un número de serie y una lista de registros (cada registro es un diccionario) y devuelve True si la bicicleta con ese número de serie está 
    dentro del parking, o False si está fuera o no tiene registros'''
    ultimo = ultimo_movimiento(serie, registros)
    if ultimo is None:
        return False
    accion = normalizar_texto(ultimo.get("accion", "")).upper()
    return accion == ACCION_ENTRADA


def puede_entrar(serie, registros):
    '''Recibe un número de serie y una lista de registros (cada registro es un diccionario) y devuelve True si la bicicleta con ese número de serie 
    puede entrar'''
    return not bici_esta_dentro(serie, registros)


def puede_salir(serie, registros):
    '''Recibe un número de serie y una lista de registros (cada registro es un diccionario) y devuelve True si la bicicleta con ese número de serie 
    puede salir'''
    return bici_esta_dentro(serie, registros)
