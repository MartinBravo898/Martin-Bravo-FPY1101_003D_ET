planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True,
    'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}

inscripciones = {
    "F001": [14990, 30],
    "F002": [22990, 10],
    "F003": [39990, 0],
    "F004": [35990, 6],
    "F005": [159990, 2],
    "F006": [18990, 15]
}


def cupos_tipo(tipo):
    total = 0
    tipo = tipo.lower()

    for codigo in planes:
        if planes[codigo][1].lower() == tipo:
            total += inscripciones[codigo][1]

    print("El total de cupos disponibles es:", total)


def busqueda_precio(p_min, p_max):
    lista = []

    for codigo in inscripciones:
        precio = inscripciones[codigo][0]
        cupos = inscripciones[codigo][1]

        if p_min <= precio <= p_max and cupos > 0:
            nombre = planes[codigo][0]
            lista.append(nombre + "--" + codigo)

    if len(lista) == 0:
        print("No hay planes en ese rango de precios.")
    else:
        lista.sort()
        print("Los planes encontrados son:", lista)


def actualizar_precio(codigo, nuevo_precio):
    codigo = codigo.upper()

    if codigo in inscripciones:
        inscripciones[codigo][0] = nuevo_precio
        return True

    return False


def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina,
                 incluye_clases, horario, precio, cupos):

    codigo = codigo.upper()

    if codigo in planes:
        return False

    planes[codigo] = [
        nombre,
        tipo,
        duracion,
        acceso_piscina,
        incluye_clases,
        horario
    ]

    inscripciones[codigo] = [precio, cupos]

    return True


def eliminar_plan(codigo):
    codigo = codigo.upper()

    if codigo in planes:
        del planes[codigo]
        del inscripciones[codigo]
        return True

    return False




def validar_codigo(codigo):
    codigo = codigo.strip().upper()

    if codigo == "":
        return False

    if codigo in planes:
        return False

    return True


def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_tipo(tipo):
    return tipo.lower() in ["mensual", "trimestral", "anual"]


def validar_duracion(duracion):
    return duracion > 0


def validar_horario(horario):
    return horario.strip() != ""


def validar_precio(precio):
    return precio > 0


def validar_cupos(cupos):
    return cupos >= 0



while True:

    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("=====================================")

    opcion = input("Ingrese opción: ")

    if opcion == "1":

        tipo = input("Ingrese tipo de plan a consultar: ")
        cupos_tipo(tipo)

    elif opcion == "2":

        while True:
            try:
                minimo = int(input("Ingrese precio mínimo: "))
                maximo = int(input("Ingrese precio máximo: "))

                if minimo >= 0 and maximo >= 0 and minimo <= maximo:
                    break

            except:
                print("Debe ingresar valores enteros")

        busqueda_precio(minimo, maximo)

    elif opcion == "3":

        while True:

            codigo = input("Ingrese código del plan: ")

            nuevo_precio = int(input("Ingrese nuevo precio: "))

            if actualizar_precio(codigo, nuevo_precio):
                print("Precio actualizado")
            else:
                print("El código no existe")

            seguir = input("¿Desea actualizar otro precio (s/n)?: ").lower()

            if seguir == "n":
                break

    elif opcion == "4":

        codigo = input("Ingrese código del plan: ")
        nombre = input("Ingrese nombre del plan: ")
        tipo = input("Ingrese tipo (mensual/trimestral/anual): ").lower()

        try:
            duracion = int(input("Ingrese duración (meses): "))
            piscina = input("¿Incluye acceso a piscina? (s/n): ").lower()
            clases = input("¿Incluye clases grupales? (s/n): ").lower()
            horario = input("Ingrese horario: ")
            precio = int(input("Ingrese precio: "))
            cupos = int(input("Ingrese cupos: "))
        except:
            print("Error en los datos.")
            continue

        acceso_piscina = piscina == "s"
        incluye_clases = clases == "s"

        if not validar_codigo(codigo):
            print("Código inválido")

        elif not validar_nombre(nombre):
            print("Nombre inválido")

        elif not validar_tipo(tipo):
            print("Tipo inválido")

        elif not validar_duracion(duracion):
            print("Duración inválida")

        elif piscina not in ["s", "n"]:
            print("Acceso a piscina inválido")

        elif clases not in ["s", "n"]:
            print("Clases inválidas")

        elif not validar_horario(horario):
            print("Horario inválido")

        elif not validar_precio(precio):
            print("Precio inválido")

        elif not validar_cupos(cupos):
            print("Cupos inválidos")

        else:

            if agregar_plan(codigo, nombre, tipo, duracion,
                            acceso_piscina, incluye_clases,
                            horario, precio, cupos):

                print("Plan agregado")
            else:
                print("El código ya existe")

    elif opcion == "5":

        codigo = input("Ingrese código del plan: ")

        if eliminar_plan(codigo):
            print("Plan eliminado")
        else:
            print("El código no existe")

    elif opcion == "6":

        print("Programa finalizado.")
        break

    else:
        print("Debe seleccionar una opción válida")