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

def agregar_paciente(lista_clinica):
    nombre_ingresado = input("Nombre del paciente: ")
    dato_edad = input("Edad del paciente: ")
    dato_temp = input("Temperatura del paciente (35.0 - 42.0): ")

    revisa_nombre = validar_nombre(nombre_ingresado)
    revisa_edad = validar_edad(dato_edad)
    revisa_temp = validar_temperatura(dato_temp)

    if revisa_nombre == False:
        print("Error: el nombre no puede estar vacío ni ser solo espacios.")
    if revisa_edad == False:
        print("Error: la edad debe ser un número entero mayor que 0.")
    if revisa_temp == False:
        print("Error: la temperatura debe ser un número entre 35.0 y 42.0.")

    if revisa_nombre and revisa_edad and revisa_temp:
        lista_clinica.append({
            "nombre": nombre_ingresado,
            "edad": int(dato_edad),
            "temperatura": float(dato_temp),
            "atendido": False
        })
        print("Paciente agregado con éxito.")
    else:
        print("No se guardó el paciente porque hay datos inválidos.")


def buscar_paciente(lista_clinica, nombre_objetivo):
    indice_hallado = -1
    for casilla in range(len(lista_clinica)):
        if lista_clinica[casilla]["nombre"] == nombre_objetivo:
            indice_hallado = casilla
    return indice_hallado


def eliminar_paciente(lista_clinica):
    nombre_borrar = input("Nombre del paciente a eliminar: ")
    ubicacion = buscar_paciente(lista_clinica, nombre_borrar)
    if ubicacion != -1:
        del lista_clinica[ubicacion]
        print("Paciente eliminado.")
    else:
        print("El paciente '" + nombre_borrar + "' no se encuentra registrado.")

def actualizar_estado(lista_clinica):
    for ficha in lista_clinica:
        if ficha["temperatura"] <= 37.0:
            ficha["atendido"] = True
        else:
            ficha["atendido"] = False


def mostrar_pacientes(lista_clinica):
    actualizar_estado(lista_clinica)
    print("=== LISTA DE PACIENTES ===")
    for ficha in lista_clinica:
        if ficha["atendido"] == True:
            etiqueta_estado = "ATENDIDO"
        else:
            etiqueta_estado = "REQUIERE ATENCION"
        print("Nombre:", ficha["nombre"])
        print("Edad:", ficha["edad"])
        print("Temperatura:", ficha["temperatura"])
        print("Estado:", etiqueta_estado)
        print("********************************************")


# Programa que ve el cliente
lista_clinica = []

while True:
    mostrar_menu()
    seleccion = leer_opcion()

    if seleccion == 1:
        agregar_paciente(lista_clinica)
    elif seleccion == 2:
        nombre_consulta = input("Nombre del paciente a buscar: ")
        ubicacion = buscar_paciente(lista_clinica, nombre_consulta)
        if ubicacion != -1:
            print("Encontrado en la posición:", ubicacion)
            print("Nombre:", lista_clinica[ubicacion]["nombre"])
            print("Edad:", lista_clinica[ubicacion]["edad"])
            print("Temperatura:", lista_clinica[ubicacion]["temperatura"])
            print("Atendido:", lista_clinica[ubicacion]["atendido"])
        else:
            print("Paciente no encontrado.")
    elif seleccion == 3:
        eliminar_paciente(lista_clinica)
    elif seleccion == 4:
        actualizar_estado(lista_clinica)
        print("Estados actualizados.")
    elif seleccion == 5:
        mostrar_pacientes(lista_clinica)
    elif seleccion == 6:
        print("Gracias por usar el sistema. Vuelva Pronto")
        break

# Yo estructure el programa separando cada tarea en funciones y pasando la lista de pacientes como parametro en vez de usar variables globales, asi cada funcion recibe lo que necesita y deja el codigo mas ordenado y facil de revisar, ademas deje buscar_paciente devolviendo -1 cuando no encuentra a alguien para reutilizar esa misma logica al buscar y al eliminar sin repetir codigo, y en el ciclo principal use while True con break en la opcion 6 para salir