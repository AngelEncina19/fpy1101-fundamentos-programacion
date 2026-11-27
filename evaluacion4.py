def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar paciente")
    print("2. Buscar paciente")
    print("3. Eliminar paciente")
    print("4. Actualizar estado")
    print("5. Mostrar pacientes")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    elegida = 0
    while elegida == 0:
        tecla = input("Elige una opción (1-6): ")
        if tecla == "1" or tecla == "2" or tecla == "3" or tecla == "4" or tecla == "5" or tecla == "6":
            elegida = int(tecla)
        else:
            print("Opción inválida. Ingresa un número del 1 al 6.")
    return elegida


def validar_nombre(texto_nombre):
    cumple = False
    if texto_nombre != "":
        for caracter in texto_nombre:
            if caracter != " ":
                cumple = True
    return cumple


def validar_edad(dato_edad):
    cumple = False
    try:
        numero_edad = int(dato_edad)
        if numero_edad > 0:
            cumple = True
    except:
        cumple = False
    return cumple


def validar_temperatura(dato_temp):
    cumple = False
    try:
        grados = float(dato_temp)
        if grados >= 35.0 and grados <= 42.0:
            cumple = True
    except:
        cumple = False
    return cumple