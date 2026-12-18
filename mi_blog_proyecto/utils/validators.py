#funciones de validacion de datos
def validar_texto_no_vacio(texto):
    return texto.strip() != ""


def validar_opcion_menu(opcion, opciones_validas):
    return opcion in opciones_validas
