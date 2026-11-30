import funciones
from funciones_sql import crear_tabla
from colorama import Fore, Back, init
init(autoreset=True)

crear_tabla()

lista_inventario = [
    ["Manzana", "", 2000, 150, "Frutas"],
    ["Manteca", "", 5000, 300, "Lacteos"],
    ["Pan Lactal", "", 1500, 250, "Panaderia"],
    ["Banana ecuador", "Importada desde Ecuador, precio latente de cambios por importación", 2000, 320, "Frutas"],
    ["Banana roja", "", 1000, 450, "Frutas"],
    ["Lechuga", "", 2500, 100, "Verduras"]
]

#MAIN
while True:
    print("\n\n")
    print(Fore.CYAN + "\t\tTRABAJO FINAL" + Fore.RESET)
    print("")
    print(Fore.CYAN + "\t1. " + Fore.RESET + "Agregar producto")
    print(Fore.CYAN + "\t2. " + Fore.RESET + "Mostrar productos")
    print(Fore.CYAN + "\t3. " + Fore.RESET + "Buscar y actualizar productos")
    print(Fore.CYAN + "\t4. " + Fore.RESET + "Eliminar productos")
    print(Fore.CYAN + "\t5. " + Fore.RESET + "Mostrar reporte de stock con límite de carga")
    print(Fore.BLACK + "\t0. " + Fore.RESET + "Salir")
    print("")

    ingreso = input(">: ").strip()
    print("\n\n")
    match ingreso:

        case "1": #AGREGAR PRODUCTO
            print(Fore.CYAN + "\t\tREGISTRAR PRODUCTOS" + Fore.RESET)
            funciones.agregar_producto()

        case "2": #MOSTRAR TODOS LOS PRODUCTOS
            print(Fore.CYAN + "\t\tMOSTRAR PRODUCTOS" + Fore.RESET)
            print()
            funciones.mostrar_todos_los_productos()           

        case "3": #BUSCAR Y ACTUALIZAR PRODUCTO POR ID O NOMBRE
            funciones.mostrar_todos_los_nombres_del_inventario_con_id()
            funciones.actualizar_inventario()

        case "4": #ELIMINAR PRODUCTO POR ID
            print(Fore.CYAN + "\t\tELIMINAR PRODUCTO" + Fore.RESET)
            print()
            funciones.eliminar_producto()

        case "5": #MOSTRAR REPORTE DE STOCK CON CARGA MÍNIMA
            funciones.reporte_limite_stock()

        case "0":
            input(Back.BLACK + "\tSALIENDO... Muchas Gracias" + Back.RESET)

            break
        case _:
            input(Back.BLACK + "ERROR, INGRESE UNA OPCIÓN VÁLIDA..." + Back.RESET)



