import sqlite3

DB_NAME = "inventory.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

# 1. Crear 5 productos
def crear_producto(nombre, categoria, cantidad, precio):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO productos (nombre, categoria, cantidad, precio) VALUES (?, ?, ?, ?)",
        (nombre, categoria, cantidad, precio)
    )
    conn.commit()
    conn.close()
    print(f"✅ Producto '{nombre}' creado")

# 2. Consultar producto por ID
def consultar_producto(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos WHERE id = ?", (id,))
    row = cursor.fetchone()
    conn.close()
    print(f"🔍 Consulta ID {id}:", row)

# 3. Actualizar cantidad
def actualizar_producto(id, cantidad):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE productos SET cantidad = ? WHERE id = ?", (cantidad, id))
    conn.commit()
    conn.close()
    print(f"✏️ Producto {id} actualizado a cantidad {cantidad}")

# 4. Eliminar producto
def eliminar_producto(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM productos WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    print(f"🗑️ Producto {id} eliminado")

# 5. Listar todos
def listar_productos():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos")
    rows = cursor.fetchall()
    conn.close()
    print("\n📦 Lista de productos:")
    for row in rows:
        print(f"  ID:{row[0]} | {row[1]} | {row[2]} | Cant:{row[3]} | ${row[4]}")

# 6. Valor total
def calcular_valor_total():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(cantidad * precio) FROM productos")
    total = cursor.fetchone()[0]
    conn.close()
    print(f"\n💰 Valor total del inventario: ${total or 0}")

# 7. Productos agotados
def productos_agotados():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos WHERE cantidad = 0")
    rows = cursor.fetchall()
    conn.close()
    print("\n⚠️ Productos agotados:", rows if rows else "Ninguno")

# 8. Producto más costoso
def producto_mas_costoso():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos ORDER BY precio DESC LIMIT 1")
    row = cursor.fetchone()
    conn.close()
    print(f"\n💎 Producto más costoso: {row}")

# 9. Estadísticas
def estadisticas():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*), AVG(cantidad), AVG(precio), SUM(cantidad * precio) FROM productos")
    total, prom_cant, prom_precio, valor = cursor.fetchone()
    conn.close()
    print(f"\n📊 Estadísticas:")
    print(f"  Total productos: {total}")
    print(f"  Promedio cantidad: {prom_cant:.2f}")
    print(f"  Promedio precio: ${prom_precio:.2f}")
    print(f"  Valor total: ${valor or 0}")

# --- EJECUTAR TODAS LAS PRUEBAS ---
crear_producto("Laptop", "Electrónica", 10, 1500000)
crear_producto("Mouse", "Electrónica", 25, 45000)
crear_producto("Escritorio", "Muebles", 0, 350000)
crear_producto("Silla Ergonómica", "Muebles", 5, 280000)
crear_producto("Teclado Mecánico", "Electrónica", 15, 120000)

consultar_producto(1)
actualizar_producto(2, 30)
listar_productos()
calcular_valor_total()
productos_agotados()
producto_mas_costoso()
estadisticas()
eliminar_producto(3)
listar_productos()