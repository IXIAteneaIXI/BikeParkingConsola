# PLANTILLA DE src/main.py
#
# Aquí vas a escribir los menús, el flujo del programa y las operaciones.
# NO escribas docstrings en este archivo: los redactarás en la Fase 3.
# Lee cada TODO y completa la función. Mientras una función esté pendiente
# conserva el "pass" para que el archivo se pueda ejecutar.

from datetime import datetime

import config
from data_utils import csv_utils, validators


# ---------------------------------------------------------------------------
# Utilidades de consola
# ---------------------------------------------------------------------------

def pausar():
    '''Detiene la ejecución del programa hasta que el usuario pulse Enter para volver al menú principal
No recibe parámetros y no devuelve ningún valor'''

    input("Pulsa Enter para volver al menú...")



def confirmar_salida():
    '''Solicita confirmación al usuario antes de salir del programa. Devuelve True si el usuario confirma la salida, False en caso contrario
    Devuelve True si el usuario confirma la salida, False en caso contrario'''
    while True:
        respuesta = input("¿Seguro que quieres salir? (s/n): ").strip().lower()
        if respuesta == "s":
            return True
        elif respuesta == "n":
            return False
        else:
            print("ERROR: opción no válida. Por favor, responde 's' o 'n'.")


def ahora():
    '''Devuelve la fecha y hora actual en el formato definido en config.FORMATO_TIMESTAMP
No recibe parámetros y devuelve un string con la fecha y hora actual en el formato definido en config.FORMATO_TIMESTAMP'''
    return datetime.now().strftime(config.FORMATO_TIMESTAMP)


# ---------------------------------------------------------------------------
# Menús
# ---------------------------------------------------------------------------

def mostrar_menu_principal():
    '''Muestra el menú principal del programa en la consola
    No recibe parámetros y no devuelve ningún valor'''    
    print()
    print("==🚲== SISTEMA DE PARKING DE BICIS ==🚲==")
    print("1) Gestión de usuarios y bicis")
    print("2) Registrar ENTRADA (IN)")
    print("3) Registrar SALIDA (OUT)")
    print("0) Salir")
    print("---------------------------------------")


def mostrar_menu_gestion():
    '''Muestra el menú de gestión de usuarios y bicis en la consola
    No recibe parámetros y no devuelve ningún valor'''
    print()
    print("--- GESTIÓN DE USUARIOS Y BICIS ---")
    print("1) Añadir usuario")
    print("2) Eliminar usuario")
    print("3) Añadir bici")
    print("4) Eliminar bici")
    print("0) Volver")
    print("----------------------------------")


def menu_gestion():
    '''Muestra el menú de gestión de usuarios y bicis y gestiona las opciones seleccionadas por el usuario
    Solicita una opción al usuario y ejecuta la operación correspondiente
    (añadir o eliminar usuarios y bicicletas) hasta que elige volver ('0')
    No recibe parámetros y no devuelve ningún valor'''
    continuar = True
    while continuar:
        mostrar_menu_gestion()
        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            anadir_usuario()
            pausar()
        elif opcion == "2":
            eliminar_usuario()
            pausar()
        elif opcion == "3":
            anadir_bici()
            pausar()
        elif opcion == "4":
            eliminar_bici()
            pausar()
        elif opcion == "0":
            continuar = False
        else:
            print("ERROR: opción no válida. Elige una opción del 0 al 4.")


def menu_principal():
    '''Muestra el menú principal del programa y gestiona las opciones seleccionadas por el usuario
    No recibe parámetros y no devuelve ningún valor'''
    continuar = True
    while continuar:
        mostrar_menu_principal()
        opcion = input("Elige una opción: ").strip()
        if opcion == "1":
            menu_gestion()
        elif opcion == "2":
            registrar_entrada()
            pausar()
        elif opcion == "3":
            registrar_salida()
            pausar()
        elif opcion == "0":
            if confirmar_salida():
                print("Hasta pronto.")
                continuar = False
        else:
            print("ERROR: opción no válida. Elige una opción del 0 al 3.")


# ---------------------------------------------------------------------------
# Usuarios
# ---------------------------------------------------------------------------

def anadir_usuario():
    '''Solicita los datos de un nuevo usuario (DNI, nombre y email) y lo añade al fichero CSV de usuarios
    Valida que el DNI tenga el formato correcto y sea único, que el nombre no esté vacío y que el email tenga un formato válido y sea único
    No recibe parámetros y no devuelve ningún valor'''
    usuarios = csv_utils.leer_csv_dic(config.USUARIOS_PATH)
    dni = validators.normalizar_dni(input("DNI: "))
    if not validators.es_dni_valido(dni):
        print("ERROR: el DNI debe tener 8 dígitos seguidos de una letra.")
        return
    if not validators.es_dni_unico(dni, usuarios):
            print(f"ERROR: ya existe un usuario con el DNI {dni}.")
            return
    nombre = validators.normalizar_texto(input("Nombre: "))
    if not validators.campo_no_vacio(nombre):
        print("ERROR: el nombre es obligatorio.")
        return
    email = validators.normalizar_email(input("Email: "))
    if not validators.es_email_valido(email):
        print("ERROR: el formato del correo electrónico no es válido.")
        return   
    if not validators.es_email_unico(email, usuarios):
        print(f"ERROR: ya existe un usuario con el email {email}.")
        return
    usuarios.append({
        "dni": dni,
        "nombre": nombre,
        "email": email,
    })
    csv_utils.escribir_csv_dic(
        config.USUARIOS_PATH,
        usuarios,
        config.USUARIOS_CAMPOS,
    )
    print(f"OK: usuario {dni} añadido correctamente.")


def eliminar_usuario():
    '''Solicita el DNI de un usuario y lo elimina del fichero CSV de usuarios
    Valida que el DNI exista y que el usuario no tenga bicicletas registradas antes de eliminarlo
    No recibe parámetros y no devuelve ningún valor'''
    dni = validators.normalizar_dni(input("DNI del usuario a eliminar: "))

    if not validators.campo_no_vacio(dni):
        print("ERROR: el DNI no puede estar vacío.")
        return
    usuarios = csv_utils.leer_csv_dic(config.USUARIOS_PATH)
    if not validators.existe_usuario(dni, usuarios):
        print(f"ERROR: no existe ningún usuario con el DNI {dni}.")
        return
    bicis = csv_utils.leer_csv_dic(config.BICIS_PATH)
    if validators.usuario_tiene_bicis(dni, bicis):
        print(f"ERROR: el usuario {dni} tiene bicicletas registradas y no puede eliminarse.")
        return
    nuevos_usuarios = []
    for usuario in usuarios:
        if validators.normalizar_dni(usuario.get("dni", "")) != dni:
            nuevos_usuarios.append(usuario)
    csv_utils.escribir_csv_dic(
        config.USUARIOS_PATH,
        nuevos_usuarios,
        config.USUARIOS_CAMPOS,
    )
    print(f"OK: usuario {dni} eliminado correctamente.")


# ---------------------------------------------------------------------------
# Bicicletas
# ---------------------------------------------------------------------------

def anadir_bici():
    '''Solicita los datos de una nueva bicicleta (número de serie, DNI del propietario, marca y modelo) y la añade al fichero CSV de bicicletas
    Valida que el número de serie sea único y no esté vacío, que el DNI del propietario exista en el fichero de usuarios, y que la marca y modelo no estén vacíos
    No recibe parámetros y no devuelve ningún valor'''
    bicis = csv_utils.leer_csv_dic(config.BICIS_PATH)
    serie = validators.normalizar_texto(input("Número de serie del cuadro: "))
    if not validators.campo_no_vacio(serie):
        print("ERROR: el número de serie es obligatorio.")
        return
    if not validators.es_serie_unica(serie, bicis):
            print(f"ERROR: ya existe una bicicleta con la serie {serie}.")
            return
    usuarios = csv_utils.leer_csv_dic(config.USUARIOS_PATH)
    dni_usuario = validators.normalizar_dni(input("DNI del propietario: "))
    if not validators.existe_usuario(dni_usuario, usuarios):
            print(f"ERROR: no existe ningún usuario con el DNI {dni_usuario}.")
            return
    marca = validators.normalizar_texto(input("Marca: "))
    modelo = validators.normalizar_texto(input("Modelo: "))
    if (
        not validators.campo_no_vacio(serie)
        or not validators.campo_no_vacio(dni_usuario)
        or not validators.campo_no_vacio(marca)
        or not validators.campo_no_vacio(modelo)
    ):
        print("ERROR: todos los campos son obligatorios.")
        return   
    bicis.append({
        "serie_cuadro": serie,
        "dni_usuario": dni_usuario,
        "marca": marca,
        "modelo": modelo,
    })
    csv_utils.escribir_csv_dic(
        config.BICIS_PATH,
        bicis,
        config.BICIS_CAMPOS,
    )
    print(f"OK: bicicleta {serie} añadida correctamente.")

def eliminar_bici():
    '''Solicita el número de serie de una bicicleta y la elimina del fichero CSV de bicicletas
    Valida que el número de serie exista y que la bicicleta no esté dentro del parking antes de eliminarla
    No recibe parámetros y no devuelve ningún valor'''
    serie = validators.normalizar_texto(input("Número de serie del cuadro: "))
    if not validators.campo_no_vacio(serie):
        print("ERROR: el número de serie es obligatorio.")
        return
    bicis = csv_utils.leer_csv_dic(config.BICIS_PATH)
    if not validators.existe_bici(serie, bicis):
        print(f"ERROR: no existe ninguna bicicleta con la serie {serie}.")
        return
    registros = csv_utils.leer_csv_dic(config.REGISTROS_PATH)
    if not validators.puede_entrar(serie, registros):
        print(f"ERROR: la bicicleta {serie} está dentro del parking y no se puede eliminar.")
        return
    bicis_nuevas = []
    for bici in bicis:
        if bici["serie_cuadro"] != serie:
            bicis_nuevas.append(bici)
    csv_utils.escribir_csv_dic(
        config.BICIS_PATH,
        bicis_nuevas,
        config.BICIS_CAMPOS,
    )
    print(f"OK: bicicleta {serie} eliminada correctamente.")


# ---------------------------------------------------------------------------
# Entradas y salidas
# ---------------------------------------------------------------------------

def registrar_entrada():
    '''Solicita el número de serie de una bicicleta y registra su entrada en el parking
    Valida que el número de serie exista, que el propietario exista y que la bicicleta no esté ya dentro del parking antes de registrar la entrada
    No recibe parámetros y no devuelve ningún valor'''
    serie = validators.normalizar_texto(input("Número de serie del cuadro: "))
    if not validators.campo_no_vacio(serie):
        print("ERROR: el número de serie es obligatorio.")
        return
    bicis = csv_utils.leer_csv_dic(config.BICIS_PATH)
    bici = validators.buscar_bici(serie, bicis)
    if bici is None:
        print(f"ERROR: no existe ninguna bicicleta con la serie {serie}.")
        return
    dni_usuario = validators.normalizar_dni(bici.get("dni_usuario", ""))
    usuarios = csv_utils.leer_csv_dic(config.USUARIOS_PATH)
    if not validators.existe_usuario(dni_usuario, usuarios):
        print(f"ERROR: no existe el propietario con DNI {dni_usuario}.")
        return
    registros = csv_utils.leer_csv_dic(config.REGISTROS_PATH)
    if not validators.puede_entrar(serie, registros):
        print(f"ERROR: la bicicleta {serie} ya está dentro del parking.")
        return
    registros.append(
        {
            "timestamp": ahora(),
            "accion": config.ACCION_ENTRADA,
            "serie_cuadro": serie,
            "dni_usuario": dni_usuario,
        }
    )
    csv_utils.escribir_csv_dic(
        config.REGISTROS_PATH,
        registros,
        config.REGISTROS_CAMPOS,
    )
    print(f"OK: entrada registrada para la bicicleta {serie}.")


def registrar_salida():
    '''Solicita el número de serie de una bicicleta y registra su salida del parking
    Valida que el número de serie exista, que el propietario exista y que la bicicleta esté dentro del parking antes de registrar la salida
    No recibe parámetros y no devuelve ningún valor'''
    serie = validators.normalizar_texto(input("Número de serie del cuadro: "))
    if not validators.campo_no_vacio(serie):
        print("ERROR: el número de serie es obligatorio.")
        return
    bicis = csv_utils.leer_csv_dic(config.BICIS_PATH)
    bici = validators.buscar_bici(serie, bicis)
    if bici is None:
        print(f"ERROR: no existe ninguna bicicleta con la serie {serie}.")
        return
    dni_usuario = validators.normalizar_dni(bici.get("dni_usuario", ""))
    usuarios = csv_utils.leer_csv_dic(config.USUARIOS_PATH)
    if not validators.existe_usuario(dni_usuario, usuarios):
        print(f"ERROR: no existe el propietario con DNI {dni_usuario}.")
        return
    registros = csv_utils.leer_csv_dic(config.REGISTROS_PATH)
    if not validators.puede_salir(serie, registros):
        print(f"ERROR: la bicicleta {serie} no está dentro del parking.")
        return
    registros.append(
        {
            "timestamp": ahora(),
            "accion": config.ACCION_SALIDA,
            "serie_cuadro": serie,
            "dni_usuario": dni_usuario,
        }
    )
    csv_utils.escribir_csv_dic(
        config.REGISTROS_PATH,
        registros,
        config.REGISTROS_CAMPOS,
    )
    print(f"OK: salida registrada para la bicicleta {serie}.")


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------

def main():
    '''Función principal del programa. Prepara los ficheros CSV y muestra el menú principal
    No recibe parámetros y no devuelve ningún valor'''
    try:
        csv_utils.asegurar_csvs()
    except OSError:
        print("ERROR: no se han podido preparar los ficheros CSV de la carpeta data.")
        return
    print("Bienvenido al Sistema de Parking de Bicis.")
    menu_principal()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nHasta pronto.")
    except OSError:
        print("ERROR: no se ha podido acceder a los ficheros CSV.")

