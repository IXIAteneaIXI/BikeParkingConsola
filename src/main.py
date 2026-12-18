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
    input("Pulsa Enter para volver al menú...")



def confirmar_salida():
    while True:
        respuesta = input("¿Seguro que quieres salir? (s/n): ").strip().lower()
        if respuesta == "s":
            return True
        elif respuesta == "n":
            return False
        else:
            print("ERROR: opción no válida. Por favor, responde 's' o 'n'.")


def ahora():
    return datetime.now().strftime(config.FORMATO_TIMESTAMP)


# ---------------------------------------------------------------------------
# Menús
# ---------------------------------------------------------------------------

def mostrar_menu_principal():
    print()
    print("===== SISTEMA DE PARKING DE BICIS =====")
    print("1) Gestión de usuarios y bicis")
    print("2) Registrar ENTRADA (IN)")
    print("3) Registrar SALIDA (OUT)")
    print("0) Salir")
    print("---------------------------------------")


def mostrar_menu_gestion():
    print()
    print("--- GESTIÓN DE USUARIOS Y BICIS ---")
    print("1) Añadir usuario")
    print("2) Eliminar usuario")
    print("3) Añadir bici")
    print("4) Eliminar bici")
    print("0) Volver")
    print("----------------------------------")


def menu_gestion():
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
    dni = validators.normalizar_dni(input("DNI: "))
    nombre = validators.normalizar_texto(input("Nombre: "))
    email = validators.normalizar_email(input("Email: "))
    if (
        not validators.campo_no_vacio(dni)
        or not validators.campo_no_vacio(nombre)
        or not validators.campo_no_vacio(email)
    ):
        print("ERROR: todos los campos son obligatorios.")
        return
    if not validators.es_dni_valido(dni):
        print("ERROR: el DNI debe tener 8 dígitos seguidos de una letra.")
        return
    if not validators.es_email_valido(email):
        print("ERROR: el formato del correo electrónico no es válido.")
        return
    usuarios = csv_utils.leer_csv_dic(config.USUARIOS_PATH)
    if not validators.es_dni_unico(dni, usuarios):
        print(f"ERROR: ya existe un usuario con el DNI {dni}.")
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
    # TODO: pide los datos de una bicicleta y la guarda en bicis.csv si es válida.
    # Pasos:
    # 1. Pide número de serie del cuadro, DNI del propietario, marca y modelo.
    # 2. Normaliza los datos con validators.normalizar_texto() y, para el DNI,
    #    con validators.normalizar_dni().
    # 3. Comprueba con validators.campo_no_vacio() que los cuatro datos no
    #    estén vacíos. Si alguno lo está, "ERROR: ..." y termina.
    # 4. Lee usuarios.csv y comprueba con validators.existe_usuario() que el
    #    propietario existe. Si no existe, "ERROR: ..." y termina.
    # 5. Lee bicis.csv y comprueba con validators.es_serie_unica() que la serie
    #    no está repetida. Si ya existe, "ERROR: ..." y termina.
    # 6. Añade al final de la lista un diccionario con las claves
    #    "serie_cuadro", "dni_usuario", "marca" y "modelo".
    # 7. Guarda la lista con csv_utils.escribir_csv_dic() usando
    #    config.BICIS_CAMPOS.
    # 8. Muestra "OK: bicicleta <SERIE> añadida correctamente."
    pass


def eliminar_bici():
    # TODO: elimina una bicicleta de bicis.csv si existe y está fuera del parking.
    # Pasos:
    # 1. Pide el número de serie con input() y normalízalo con
    #    validators.normalizar_texto().
    # 2. Si está vacío, "ERROR: ..." y termina.
    # 3. Lee bicis.csv y comprueba con validators.existe_bici() que existe.
    #    Si no existe, "ERROR: ..." y termina.
    # 4. Lee registros.csv y comprueba con validators.puede_entrar() que la bici
    #    no está dentro. Si está dentro, "ERROR: ..." y termina sin borrar nada.
    # 5. Crea una lista nueva sin esa bicicleta, recorriéndola con un bucle for.
    # 6. Guarda la lista nueva con csv_utils.escribir_csv_dic(). No toques
    #    registros.csv: el historial se conserva siempre.
    # 7. Muestra "OK: bicicleta <SERIE> eliminada correctamente."
    pass


# ---------------------------------------------------------------------------
# Entradas y salidas
# ---------------------------------------------------------------------------

def registrar_entrada():
    # TODO: registra un movimiento IN si la bicicleta existe y está fuera.
    # Pasos:
    # 1. Pide el número de serie y normalízalo con validators.normalizar_texto().
    # 2. Si está vacío, "ERROR: ..." y termina.
    # 3. Lee bicis.csv y busca la bici con validators.buscar_bici(). Si es None,
    #    "ERROR: ..." y termina.
    # 4. Toma el DNI de la bici con bici.get("dni_usuario", "") y normalízalo con
    #    validators.normalizar_dni().
    # 5. Lee usuarios.csv y comprueba con validators.existe_usuario() que el
    #    propietario existe. Si no existe, "ERROR: ..." y termina.
    # 6. Lee registros.csv y comprueba con validators.puede_entrar() que la bici
    #    está fuera. Si ya está dentro, "ERROR: ..." y termina.
    # 7. Añade al final de la lista de registros un diccionario con las claves
    #    "timestamp" (usa ahora()), "accion" (config.ACCION_ENTRADA),
    #    "serie_cuadro" y "dni_usuario".
    # 8. Guarda la lista con csv_utils.escribir_csv_dic() usando
    #    config.REGISTROS_CAMPOS. No borres los movimientos anteriores.
    # 9. Muestra "OK: entrada registrada para la bicicleta <SERIE>."
    pass


def registrar_salida():
    # TODO: registra un movimiento OUT si la bicicleta existe y está dentro.
    # Pasos:
    # 1. Pide el número de serie y normalízalo con validators.normalizar_texto().
    # 2. Si está vacío, "ERROR: ..." y termina.
    # 3. Lee bicis.csv y busca la bici con validators.buscar_bici(). Si es None,
    #    "ERROR: ..." y termina.
    # 4. Toma el DNI de la bici con bici.get("dni_usuario", "") y normalízalo con
    #    validators.normalizar_dni().
    # 5. Lee usuarios.csv y comprueba con validators.existe_usuario() que el
    #    propietario existe. Si no existe, "ERROR: ..." y termina.
    # 6. Lee registros.csv y comprueba con validators.puede_salir() que la bici
    #    está dentro. Si no está dentro, "ERROR: ..." y termina.
    # 7. Añade al final de la lista de registros un diccionario con las claves
    #    "timestamp" (usa ahora()), "accion" (config.ACCION_SALIDA),
    #    "serie_cuadro" y "dni_usuario".
    # 8. Guarda la lista con csv_utils.escribir_csv_dic() usando
    #    config.REGISTROS_CAMPOS. No borres los movimientos anteriores.
    # 9. Muestra "OK: salida registrada para la bicicleta <SERIE>."
    pass


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------

def main():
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

