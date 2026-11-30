import funciones_sql
from datetime import datetime
from colorama import Fore, Back, init
init(autoreset=True)

def obtener_hora_actual():
    fecha_hora_actual = datetime.now()
    return fecha_hora_actual.strftime("%H:%M:%S")

def validar_ingreso_vacio(detalle): #ingrese una breve descripción del ingreso con su pronombre correspondiente
    ingreso = input(Fore.CYAN + f"\tIngrese {detalle}: " + Fore.RESET).lower().strip()
    while ingreso == "":
        print(Back.BLACK + "Error, Ingreso inválido" + Back.RESET)
        ingreso = input(Fore.CYAN + f"\tIngrese Nuevamente {detalle}: " + Fore.RESET)
    return ingreso

def ingreso_real_positivo(detalle):
    while True:
        try:
            ingreso = float(input(Fore.CYAN + f"\tIngrese {detalle}: " + Fore.RESET))
            if ingreso <= 0:
                print(Back.BLACK + "Error, el ingreso debe ser mayor a cero" + Back.RESET)
                continue
            break
        except ValueError:
            input(Back.BLACK + "Error, Ingreso inválido" + Back.RESET)
    return ingreso

def ingreso_entero_positivo_y_cero(detalle):
    while True:
        try:
            ingreso = int(input(Fore.CYAN + f"\tIngrese {detalle}: " + Fore.RESET))
            if ingreso < 0:
                print(Back.BLACK + "Error, el ingreso no debe ser negativo" + Back.RESET)
                continue
            break
        except ValueError:
            input(Back.BLACK + "Error, Ingreso inválido" + Back.RESET)
    return ingreso

def agregar_producto():

    #NOMBRE
    nombre = validar_ingreso_vacio("el nombre del producto")
    
    #DESCRIPCION
    descripcion = input(Fore.CYAN + "\tIngrese una descripción del producto (opcional): " + Fore.RESET)
    
    #CANTIDAD
    cantidad = ingreso_entero_positivo_y_cero("la cantidad de productos disponibles")

    #PRECIO
    precio = ingreso_real_positivo("el precio del producto")

    #CATEGORIA
    categoria = validar_ingreso_vacio("la categoría del producto")

    funciones_sql.registrar_producto(nombre, descripcion, cantidad, precio, categoria)

def mostrar_productos(lista_producto):
    print()
    if len(lista_producto) == 0:
        print("\tNo hay productos registrados...")
    else:
        for indice in range(len(lista_producto)):
            producto = lista_producto[indice]
            print(Fore.CYAN + "\tNombre: " + Fore.RESET + f"{producto[1].title()} " + Fore.CYAN + "\tPrecio: " + Fore.RESET + f"${producto[4]} ")
            print(Fore.CYAN + "\tCategoría: " + Fore.RESET + f"{producto[5].title()} " + Fore.CYAN + "\tCantidad: " + Fore.RESET + f"{producto[3]}")
            if producto[2].strip() != "":
                print(Fore.CYAN + "\tDescripción: " + Fore.RESET + f"{producto[2]}")
            print()
        input(Fore.GREEN + "Presione CALQUIER TECLA para continuar..." + Fore.RESET)

def mostrar_todos_los_productos():
    lista_inventario = funciones_sql.obtener_todos_los_productos()
    mostrar_productos(lista_inventario)

def obtener_productos_por_nombre(nombre):
    try:
        producto = funciones_sql.obtener_producto_por_nombre(nombre)
        if producto:
            mostrar_productos([producto])
            return producto
        else:
            return None
    except Exception as error:
        print(Back.BLACK + "Error, Nombre no reconocido" + Back.RESET)
        input(error)
        return None

def obtener_productos_por_id(id):
    try:
        producto = funciones_sql.obtener_producto_por_id(id)
        if producto:
            mostrar_productos([producto])
            return producto
        else:
            return None
    except Exception as error:
        print(Back.BLACK + "Error, ID no reconocido" + Back.RESET)
        input(error)
        return None

def mostrar_todos_los_nombres_del_inventario_con_id():
    lista_inventario = funciones_sql.obtener_todos_los_productos()
    if len(lista_inventario) == 0:
        input(Back.BLACK + "Error, Inventario vacío. Ingrese datos para continuar..." + Back.RESET)
    else:
        for indice in range(len(lista_inventario)):
            producto = lista_inventario[indice]
            print(f"\t{Fore.CYAN}{producto[0]}.{Fore.RESET} {producto[1].title()}")
        print()

def actualizar_inventario(): #OPCION 4 - BUSCAR Y MODIFICAR PRODUCTO POR ID
    print(Fore.CYAN + "\t\tSELECIONE PRODUCTO" + Fore.RESET)
    print()
    ingreso = input(Fore.CYAN + "ingrese el nombre o el ID del Producto: " + Fore.RESET)
    if ingreso.isnumeric():
        try:
            ingreso = int(ingreso)
            producto = obtener_productos_por_id(ingreso)
        except ValueError:
            print(Back.BLACK + "Error, ID no reconocido" + Back.RESET)
    else:
        producto = obtener_productos_por_nombre(ingreso)
    if producto:
        while True:
            print("\n\n")
            print(Fore.CYAN + "\t\tACTUALIZAR " + producto[1].upper() + Fore.RESET)
            print()
            print(Fore.CYAN + "\t1. " + Fore.RESET + "Nombre")
            print(Fore.CYAN + "\t2. " + Fore.RESET +  "Descripción")
            print(Fore.CYAN + "\t3. " + Fore.RESET + "Categoría")
            print(Fore.CYAN + "\t4. " + Fore.RESET + "Cantidad")
            print(Fore.CYAN + "\t5. " + Fore.RESET + "Precio")
            print(Fore.CYAN + "\t0. " + Fore.RESET + "Volver al menú principal")
            print()
            ingreso = input(">: ").strip()

            match(ingreso):
                case "1": #Modificar Nombre
                    nuevo_nombre = validar_ingreso_vacio("el nuevo nombre del producto")
                    funciones_sql.actualizar_nombre(producto[0], nuevo_nombre)
                    hora_actual = obtener_hora_actual()
                    input(Fore.GREEN + "\tActualización exitosa, hora " + hora_actual + Fore.RESET)
                case "2": #Modificar Descripción
                    nueva_descripcion = input(Fore.CYAN + "\tIngrese la nueva descripción del producto: " + Fore.RESET).lower().strip()
                    funciones_sql.actualizar_descripcion(producto[0], nueva_descripcion)
                    hora_actual = obtener_hora_actual()
                    input(Fore.GREEN + "\tActualización exitosa, hora " + hora_actual + Fore.RESET)
                case "3": #Modificar Categoría
                    nueva_categoria = validar_ingreso_vacio("la nueva categoría del producto")
                    funciones_sql.actualizar_categoria(producto[0], nueva_categoria)
                    hora_actual = obtener_hora_actual()
                    input(Fore.GREEN + "\tActualización exitosa, hora " + hora_actual + Fore.RESET)
                case "4": #Modificar Cantidad
                    nueva_cantidad = ingreso_entero_positivo_y_cero("la nueva cantidad del producto")
                    funciones_sql.actualizar_cantidad(producto[0], nueva_cantidad)
                    hora_actual = obtener_hora_actual()
                    input(Fore.GREEN + "\tActualización exitosa, hora " + hora_actual + Fore.RESET)
                case "5": #Modificar Precio
                    nuevo_precio = ingreso_real_positivo("el nuevo precio del producto")
                    funciones_sql.actualizar_precio(producto[0], nuevo_precio)
                    hora_actual = obtener_hora_actual()
                    input(Fore.GREEN + "\tActualización exitosa, hora " + hora_actual + Fore.RESET)
                case "0": #Volver al Menu
                    break
                case _:
                    input(Back.BLACK + "Error, Ingrese una opción válida..." + Back.RESET)
    else:
        input(Back.BLACK + "Error, ID no encontrado" + Back.RESET)

def eliminar_producto():
    try:
        id_producto = int(input(Fore.CYAN + "\tIngrese el ID del producto a eliminar: " + Fore.RESET))
        print()
        if id_producto <= 0:
            input(Back.BLACK + "Error, Ingrese una opción válida..." + Back.RESET)
            return
        
        producto = funciones_sql.obtener_producto_por_id(id_producto)
        if not producto:
            input("\tEl producto no existe...")
            return
        nombre_producto = producto[1].title()

        confirmacion = input(Fore.RED + "\tEliminar " + Fore.CYAN + f"producto {nombre_producto} (S/N): " + Fore.RESET).lower().strip()
        if confirmacion != "s":
            input("\tcancelando, " + Fore.CYAN + "Enter" + Fore.RESET + " para volver al Menú Principal")
            return

        if funciones_sql.eliminar_producto_por_id(id_producto):
            print()
            input(Fore.GREEN + f"\tProducto -{nombre_producto}- eliminado con exito..." + Fore.RESET)
    except Exception as error:
        print(Back.BLACK + "Error, ID no reconocido..." + Back.RESET)
        input(error)

def reporte_limite_stock():
    while True:
        try:
            print(Fore.CYAN + "\t\tMOSTRAR REPORTE STOCK" + Fore.RESET)
            print()
            limite = int(input(Fore.CYAN + "\tIngrese el límite de la cantidad " + Fore.RESET + "('" + Fore.CYAN + "0" + Fore.RESET + "' para volver al menu)" + Fore.CYAN + ": " + Fore.RESET))
            print()
            if limite == 0:
                break
            if limite < 0:
                input(Back.BLACK + "\tError, el límite no puede ser negativo..." + Back.RESET)
                print("\n\n")
                continue
        except ValueError:
            input(Back.BLACK + "Error, ingreso no válido..." + Back.RESET)

        productos = funciones_sql.obtener_productos_con_bajo_stock(limite)
        if not productos:
            input(f"\tNo hay productos con una cantidad igual o inferior a {limite}")
            print("\n\n")
        else:
            print(Fore.CYAN + "\n\n\t\tREPORTE STOCK" + Fore.RESET)
            print()
            mostrar_productos(productos)
            break






