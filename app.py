from flask import Flask, request, jsonify, render_template_string
import sqlite3
from database import init_db, DB_NAME

init_db()
app = Flask(__name__)

def get_connection():
    return sqlite3.connect(DB_NAME)

HTML = '''
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Inventario MCP</title>
    <style>
        body { font-family: Arial; max-width: 900px; margin: 40px auto; padding: 20px; background: #f5f5f5; }
        h1 { color: #333; }
        h2 { color: #555; border-bottom: 2px solid #007bff; padding-bottom: 5px; }
        input, select { padding: 8px; margin: 5px; border: 1px solid #ccc; border-radius: 4px; }
        button { padding: 8px 16px; background: #007bff; color: white; border: none; border-radius: 4px; cursor: pointer; margin: 5px; }
        button:hover { background: #0056b3; }
        .result { background: #fff; padding: 15px; margin: 10px 0; border-radius: 8px; border-left: 4px solid #007bff; white-space: pre-wrap; }
        .seccion { background: white; padding: 20px; margin: 15px 0; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        table { width: 100%; border-collapse: collapse; }
        th { background: #007bff; color: white; padding: 10px; }
        td { padding: 8px; border-bottom: 1px solid #eee; }
        tr:hover { background: #f0f8ff; }
    </style>
</head>
<body>
    <h1>🗃️ Sistema de Inventario MCP</h1>

    <div class="seccion">
        <h2>1. Crear Producto</h2>
        <input id="nombre" placeholder="Nombre" />
        <input id="categoria" placeholder="Categoría" />
        <input id="cantidad" type="number" placeholder="Cantidad" />
        <input id="precio" type="number" placeholder="Precio" />
        <button onclick="crearProducto()">Crear Producto</button>
        <div id="res-crear" class="result" style="display:none"></div>
    </div>

    <div class="seccion">
        <h2>2. Consultar Producto por ID</h2>
        <input id="consultar-id" type="number" placeholder="ID del producto" />
        <button onclick="consultarProducto()">Consultar</button>
        <div id="res-consultar" class="result" style="display:none"></div>
    </div>

    <div class="seccion">
        <h2>3. Actualizar Cantidad</h2>
        <input id="actualizar-id" type="number" placeholder="ID del producto" />
        <input id="nueva-cantidad" type="number" placeholder="Nueva cantidad" />
        <button onclick="actualizarProducto()">Actualizar</button>
        <div id="res-actualizar" class="result" style="display:none"></div>
    </div>

    <div class="seccion">
        <h2>4. Eliminar Producto</h2>
        <input id="eliminar-id" type="number" placeholder="ID del producto" />
        <button onclick="eliminarProducto()" style="background:#dc3545">Eliminar</button>
        <div id="res-eliminar" class="result" style="display:none"></div>
    </div>

    <div class="seccion">
        <h2>5. Listar Todos los Productos</h2>
        <button onclick="listarProductos()">Ver todos</button>
        <div id="res-listar" class="result" style="display:none"></div>
    </div>

    <div class="seccion">
        <h2>6. Valor Total del Inventario</h2>
        <button onclick="valorTotal()">Calcular</button>
        <div id="res-valor" class="result" style="display:none"></div>
    </div>

    <div class="seccion">
        <h2>7. Productos Agotados</h2>
        <button onclick="agotados()">Ver agotados</button>
        <div id="res-agotados" class="result" style="display:none"></div>
    </div>

    <div class="seccion">
        <h2>8. Producto Más Costoso</h2>
        <button onclick="masCostoso()">Ver más costoso</button>
        <div id="res-costoso" class="result" style="display:none"></div>
    </div>

    <div class="seccion">
        <h2>9. Estadísticas Generales</h2>
        <button onclick="estadisticas()">Ver estadísticas</button>
        <div id="res-estadisticas" class="result" style="display:none"></div>
    </div>

    <script>
        async function post(url, data) {
            const r = await fetch(url, { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(data) });
            return await r.json();
        }
        async function get(url) {
            const r = await fetch(url);
            return await r.json();
        }
        function mostrar(id, data) {
            const el = document.getElementById(id);
            el.style.display = 'block';
            el.textContent = JSON.stringify(data, null, 2);
        }
        async function crearProducto() {
            const data = await post('/crear', { nombre: document.getElementById('nombre').value, categoria: document.getElementById('categoria').value, cantidad: parseInt(document.getElementById('cantidad').value), precio: parseFloat(document.getElementById('precio').value) });
            mostrar('res-crear', data);
        }
        async function consultarProducto() {
            const data = await get('/consultar/' + document.getElementById('consultar-id').value);
            mostrar('res-consultar', data);
        }
        async function actualizarProducto() {
            const data = await post('/actualizar', { id: parseInt(document.getElementById('actualizar-id').value), cantidad: parseInt(document.getElementById('nueva-cantidad').value) });
            mostrar('res-actualizar', data);
        }
        async function eliminarProducto() {
            const data = await post('/eliminar', { id: parseInt(document.getElementById('eliminar-id').value) });
            mostrar('res-eliminar', data);
        }
        async function listarProductos() {
            const data = await get('/listar');
            mostrar('res-listar', data);
        }
        async function valorTotal() {
            const data = await get('/valor-total');
            mostrar('res-valor', data);
        }
        async function agotados() {
            const data = await get('/agotados');
            mostrar('res-agotados', data);
        }
        async function masCostoso() {
            const data = await get('/mas-costoso');
            mostrar('res-costoso', data);
        }
        async function estadisticas() {
            const data = await get('/estadisticas');
            mostrar('res-estadisticas', data);
        }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/crear', methods=['POST'])
def crear():
    d = request.json
    conn = get_connection()
    conn.execute("INSERT INTO productos (nombre, categoria, cantidad, precio) VALUES (?, ?, ?, ?)",
                 (d['nombre'], d['categoria'], d['cantidad'], d['precio']))
    conn.commit()
    conn.close()
    return jsonify({"mensaje": "Producto creado exitosamente ✅"})

@app.route('/consultar/<int:id>')
def consultar(id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM productos WHERE id = ?", (id,)).fetchone()
    conn.close()
    if row:
        return jsonify({"id": row[0], "nombre": row[1], "categoria": row[2], "cantidad": row[3], "precio": row[4]})
    return jsonify({"error": "Producto no encontrado"})

@app.route('/actualizar', methods=['POST'])
def actualizar():
    d = request.json
    conn = get_connection()
    conn.execute("UPDATE productos SET cantidad = ? WHERE id = ?", (d['cantidad'], d['id']))
    conn.commit()
    conn.close()
    return jsonify({"mensaje": "Producto actualizado correctamente ✅"})

@app.route('/eliminar', methods=['POST'])
def eliminar():
    d = request.json
    conn = get_connection()
    conn.execute("DELETE FROM productos WHERE id = ?", (d['id'],))
    conn.commit()
    conn.close()
    return jsonify({"mensaje": "Producto eliminado correctamente ✅"})

@app.route('/listar')
def listar():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM productos").fetchall()
    conn.close()
    return jsonify([{"id": r[0], "nombre": r[1], "categoria": r[2], "cantidad": r[3], "precio": r[4]} for r in rows])

@app.route('/valor-total')
def valor_total():
    conn = get_connection()
    total = conn.execute("SELECT SUM(cantidad * precio) FROM productos").fetchone()[0]
    conn.close()
    return jsonify({"valor_total_inventario": total or 0})

@app.route('/agotados')
def agotados():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM productos WHERE cantidad = 0").fetchall()
    conn.close()
    return jsonify([{"id": r[0], "nombre": r[1], "categoria": r[2], "cantidad": r[3], "precio": r[4]} for r in rows])

@app.route('/mas-costoso')
def mas_costoso():
    conn = get_connection()
    row = conn.execute("SELECT * FROM productos ORDER BY precio DESC LIMIT 1").fetchone()
    conn.close()
    if row:
        return jsonify({"id": row[0], "nombre": row[1], "categoria": row[2], "cantidad": row[3], "precio": row[4]})
    return jsonify({"error": "No hay productos"})

@app.route('/estadisticas')
def estadisticas():
    conn = get_connection()
    total, prom_cant, prom_precio, valor = conn.execute(
        "SELECT COUNT(*), AVG(cantidad), AVG(precio), SUM(cantidad * precio) FROM productos").fetchone()
    conn.close()
    return jsonify({"total_productos": total, "promedio_cantidad": round(prom_cant or 0, 2),
                    "promedio_precio": round(prom_precio or 0, 2), "valor_total": valor or 0})

if __name__ == '__main__':
    app.run(debug=True, port=5000)