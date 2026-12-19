def leer_opcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Ingrese opción: "))
            if opcion < 1 or opcion > 6:
                print("Debe seleccionar una opción válida")
        except:
            print("Debe seleccionar una opción válida")
            opcion = 0
    return opcion

def unidades_categoria(herramientas, bodega, categoria):
    categoria_buscada = categoria.strip().lower()
    total_unidades = 0
    for codigo in herramientas:
        if herramientas[codigo][1].lower() == categoria_buscada:
            total_unidades += bodega[codigo][1]
    print(f"El total de unidades disponibles es: {total_unidades}")

def busqueda_precio(herramientas, bodega, p_min, p_max):
    encontradas = []
    for codigo in bodega:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]
        if p_min <= precio <= p_max and unidades != 0:
            nombre = herramientas[codigo][0]
            encontradas.append(f"{nombre}--{codigo}")
    encontradas.sort()
    if len(encontradas) == 0:
        print("No hay herramientas en ese rango de precios.")
    else:
        print(f"Las herramientas encontradas son: {encontradas}")

def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        if clave == codigo:
            return True
    return False

def actualizar_precio(bodega, codigo, nuevo_precio):
    if buscar_codigo(bodega, codigo):
        bodega[codigo][0] = nuevo_precio
        return True
    return False

def validar_codigo(codigo):
    return len(codigo.strip()) > 0

def validar_nombre(nombre):
    return len(nombre.strip()) > 0

def validar_categoria(categoria):
    return len(categoria.strip()) > 0

def validar_subcategoria(subcategoria):
    return len(subcategoria.strip()) > 0

def validar_marca(marca):
    return len(marca.strip()) > 0

def validar_pais(pais_origen):
    return len(pais_origen.strip()) > 0

def validar_electrica(respuesta):
    return respuesta.strip().lower() in ["s", "n"]

def validar_precio(precio):
    return precio > 0

def validar_unidades(unidades):
    return unidades >= 0

def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, pais_origen, es_electrica, precio, unidades):
    if buscar_codigo(herramientas, codigo):
        return False
    herramientas[codigo] = [nombre, categoria, subcategoria, marca, pais_origen, es_electrica]
    bodega[codigo] = [precio, unidades]
    return True

def eliminar_herramienta(herramientas, bodega, codigo):
    if buscar_codigo(herramientas, codigo):
        del herramientas[codigo]
        del bodega[codigo]
        return True
    return False

def registrar_nueva_herramienta(herramientas, bodega):
    codigo = input("Ingrese código de la herramienta: ").strip().upper()
    if not validar_codigo(codigo):
        print("Error: El código no puede estar vacío.")
        return

    nombre = input("Ingrese nombre: ").strip()
    if not validar_nombre(nombre):
        print("Error: El nombre no puede estar vacío.")
        return

    categoria = input("Ingrese categoría: ").strip()
    if not validar_categoria(categoria):
        print("Error: La categoría no puede estar vacía.")
        return

    subcategoria = input("Ingrese subcategoría: ").strip()
    if not validar_subcategoria(subcategoria):
        print("Error: La subcategoría no puede estar vacía.")
        return

    marca = input("Ingrese marca: ").strip()
    if not validar_marca(marca):
        print("Error: La marca no puede estar vacía.")
        return

    pais_origen = input("Ingrese país de origen: ").strip()
    if not validar_pais(pais_origen):
        print("Error: El país de origen no puede estar vacío.")
        return

    resp_elec = input("¿Es eléctrica? (s/n): ").strip().lower()
    if not validar_electrica(resp_elec):
        print("Error: Debe ingresar 's' o 'n'.")
        return
    es_electrica = (resp_elec == "s")

    try:
        precio = int(input("Ingrese precio: "))
    except:
        print("Error: El precio debe ser un número entero.")
        return

    if not validar_precio(precio):
        print("Error: El precio debe ser mayor que cero.")
        return

    try:
        unidades = int(input("Ingrese unidades: "))
    except:
        print("Error: Las unidades deben ser un número entero.")
        return

    if not validar_unidades(unidades):
        print("Error: Las unidades deben ser mayor o igual a cero.")
        return

    if agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, pais_origen, es_electrica, precio, unidades):
        print("Herramienta agregada")
    else:
        print("El código ya existe")

herramientas = {
    'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
    'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
    'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
    'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
    'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
    'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True]
}

bodega = {
    'H001': [89990, 8],
    'H002': [12990, 15],
    'H003': [149990, 3],
    'H004': [199990, 0],
    'H005': [34990, 6],
    'H006': [79990, 4]
}

opcion = 0

while opcion != 6:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=====================================")

    opcion = leer_opcion()

    match opcion:
        case 1:
            categoria = input("Ingrese categoría a consultar: ")
            unidades_categoria(herramientas, bodega, categoria)

        case 2:
            rango_valido = False
            while not rango_valido:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min < 0 or p_max < 0 or p_min > p_max:
                        print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                    else:
                        rango_valido = True
                except:
                    print("Debe ingresar valores enteros")
            busqueda_precio(herramientas, bodega, p_min, p_max)

        case 3:
            continuar = "s"
            while continuar == "s":
                codigo = input("Ingrese código de la herramienta: ").strip().upper()
                precio_valido = False
                nuevo_precio = 0
                while not precio_valido:
                    try:
                        nuevo_precio = int(input("Ingrese nuevo precio: "))
                        if nuevo_precio > 0:
                            precio_valido = True
                        else:
                            print("El precio debe ser un entero mayor que cero")
                    except:
                        print("Debe ingresar valores enteros")

                if actualizar_precio(bodega, codigo, nuevo_precio):
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                continuar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                while continuar not in ["s", "n"]:
                    continuar = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

        case 4:
            registrar_nueva_herramienta(herramientas, bodega)

        case 5:
            codigo = input("Ingrese código de la herramienta a eliminar: ").strip().upper()
            if eliminar_herramienta(herramientas, bodega, codigo):
                print("Herramienta eliminada")
            else:
                print("El código no existe")

        case 6:
            print("Programa finalizado.")