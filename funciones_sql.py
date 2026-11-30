import sqlite3
from datetime import datetime
from colorama import Fore, Back, init
init(autoreset=True)

def conectar():
    conexion = sqlite3.connect("inventario.db")
    return conexion

def crear_tabla():
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute('''
        CREATE TABLE IF NOT EXISTS inventario (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT
        )
        ''')
        conexion.commit()
    except sqlite3.Error as error:
        print(Back.BLACK + "Error al crear la tabla")
        input(error + Back.RESET)                            
    finally:
        conexion.close()

def registrar_producto(nombre, descripcion, cantidad, precio, categoria):
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO inventario (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """,(nombre, descripcion, cantidad, precio, categoria))

        conexion.commit()
        fecha_hora_actual = datetime.now()
        input(Fore.GREEN + "\tRegistro exitoso, hora " + fecha_hora_actual.strftime("%H:%M:%S") + Fore.RESET)
    except Exception as error:
        print(Back.BLACK + "Error al registrar el producto" + Back.RESET)
        input(error)
    finally:
        conexion.close()

def agregar_columna(columna, tipo_dato, valor_default):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(f"""
        ALTER TABLE productos
        ADD COLUMN {columna} {tipo_dato} {valor_default}
    """)
    conexion.close()

def actualizar_precio(id_producto, nuevo_precio):
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
        UPDATE inventario
        SET precio = ?
        WHERE id = ?
        """, (nuevo_precio, id_producto))
        conexion.commit()
    except Exception as error:
        print(Back.BLACK + "Error al actualizar el precio" + Back.RESET)
        input(error)
    finally:
        conexion.close()

def actualizar_nombre(id_producto, nuevo_nombre):
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
        UPDATE inventario
        SET nombre = ?
        WHERE id = ?
        """, (nuevo_nombre, id_producto))
        conexion.commit()
    except Exception as error:
        print(Back.BLACK + "Error al actualizar el producto" + Back.RESET)
        input(error)
    finally:
        conexion.close()

def actualizar_descripcion(id_producto, nueva_descripcion):
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
        UPDATE inventario
        SET descripcion = ?
        WHERE id = ?
        """, (nueva_descripcion, id_producto))
        conexion.commit()
    except Exception as error:
        print(Back.BLACK + "Error al actualizar la descripción" + Back.RESET)
        input(error)
    finally:
        conexion.close()

def actualizar_cantidad(id_producto, nueva_cantidad):
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
        UPDATE inventario
        SET cantidad = ?
        WHERE id = ?
        """, (nueva_cantidad, id_producto))
        conexion.commit()
    except Exception as error:
        print(Back.BLACK + "Error al actualizar la cantidad" + Back.RESET)
        input(error)
    finally:
        conexion.close()

def actualizar_categoria(id_producto, nueva_categoria):
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
        UPDATE inventario
        SET categoria = ?
        WHERE id = ?
        """, (nueva_categoria, id_producto))
        conexion.commit()
    except Exception as error:
        print(Back.BLACK + "Error al actualizar la categoría" + Back.RESET)
        input(error)
    finally:
        conexion.close()

def eliminar_producto_por_id(id_producto):
    try:
        conexion = conectar()     
        cursor = conexion.cursor()
        cursor.execute("""
        DELETE FROM inventario
        WHERE id = ?
        """, (id_producto,))
        conexion.commit()
        return cursor.rowcount > 0
    except Exception as error:
        print(Back.BLACK + "Error, no se pudo eliminar producto" + Back.RESET)
        input(error)
        return False
    finally:
        conexion.close()

def obtener_producto_por_nombre(nombre_producto):
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT *
            FROM inventario
            WHERE nombre = ?
        """,(nombre_producto,)) #Esta es una Tupla, OBLIGATORIO poner coma
        return cursor.fetchone()
    
    except Exception as error:
        print(Back.BLACK + "Error al obtener producto" + Back.RESET)
        input(error)
        return None
    finally:
        conexion.close()

def obtener_producto_por_id(id_producto):
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            SELECT *
            FROM inventario
            WHERE id = ?
        """,(id_producto,)) #Esta es una Tupla, OBLIGATORIO poner coma
        return cursor.fetchone()
    
    except Exception as error:
        print(Back.BLACK + "Error al obtener producto" + Back.RESET)
        input(error)
        return None
    finally:
        conexion.close()

def obtener_todos_los_productos():
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
        SELECT *
        FROM inventario
        """)
        return cursor.fetchall()
    except Exception as error:
        print(Back.BLACK + "Error al obtener todos los productos" + Back.RESET)
        input(error)
        return []
    finally:
        conexion.close()

def obtener_productos_con_bajo_stock(limite):
    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
        SELECT * FROM inventario
        WHERE cantidad <= ?
        ORDER BY cantidad ASC, nombre, id ASC
        """,(limite,))
        return cursor.fetchall()
    except Exception as error:
        print(Back.BLACK + "Error al generar reporte de Stock" + Back.RESET)
        input(error)
        return []
    finally:
        conexion.close()







