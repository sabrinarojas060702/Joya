from flask import Flask, render_template, request, jsonify, redirect, url_for, send_from_directory
import json
import os
import uuid
from datetime import datetime
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Configuración de carpetas
app.template_folder = 'templates'

# Configuración para subida de archivos
app.config['UPLOAD_FOLDER'] = 'img'
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB máximo
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_uploaded_file(file):
    if file and allowed_file(file.filename):
        # Generar un nombre único para el archivo
        original_filename = secure_filename(file.filename)
        filename_parts = original_filename.rsplit('.', 1)
        unique_filename = f"{filename_parts[0]}_{uuid.uuid4().hex[:8]}.{filename_parts[1]}"
        
        # Guardar el archivo
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(file_path)
        return unique_filename
    return None

# Función de filtro personalizada para Jinja2 - calcular valor total del inventario
@app.template_filter('valor_total_inventario')
def valor_total_inventario(productos):
    """Calcula el valor total del inventario (suma de precio × stock para cada producto)"""
    return sum(p['precio'] * p['stock'] for p in productos)

# Archivo JSON para inventario
INVENTARIO_FILE = 'inventario.json'

# Inicializar inventario si no existe
def inicializar_inventario():
    if not os.path.exists(INVENTARIO_FILE):
        productos_iniciales = [
            {
                "id": 1,
                "nombre": "Anillo Aurora",
                "precio": 100.0,
                "categoria": "Anillo",
                "imagen": "an.jpeg",
                "stock": 10
            },
            {
                "id": 2,
                "nombre": "Aretes Rose",
                "precio": 85.0,
                "categoria": "Aretes",
                "imagen": "are.jpeg",
                "stock": 15
            },
            {
                "id": 3,
                "nombre": "Dije Corazón",
                "precio": 65.0,
                "categoria": "Dijes",
                "imagen": "dije.jpeg",
                "stock": 8
            },
            {
                "id": 4,
                "nombre": "Tobillera Elegante",
                "precio": 75.0,
                "categoria": "Tobilleras",
                "imagen": "tobillera.jpeg",
                "stock": 12
            },
            {
                "id": 5,
                "nombre": "Gargantilla Dorada",
                "precio": 120.0,
                "categoria": "Gargantilla",
                "imagen": "gargantilla.jpeg",
                "stock": 5
            },
            {
                "id": 6,
                "nombre": "Esclava Plata",
                "precio": 90.0,
                "categoria": "Esclavas",
                "imagen": "esclava.jpeg",
                "stock": 7
            }
        ]
        with open(INVENTARIO_FILE, 'w', encoding='utf-8') as f:
            json.dump(productos_iniciales, f, indent=4, ensure_ascii=False)

# Leer inventario
def leer_inventario():
    try:
        with open(INVENTARIO_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        inicializar_inventario()
        return leer_inventario()

# Guardar inventario
def guardar_inventario(productos):
    with open(INVENTARIO_FILE, 'w', encoding='utf-8') as f:
        json.dump(productos, f, indent=4, ensure_ascii=False)

# Generar ID único
def generar_id():
    productos = leer_inventario()
    if not productos:
        return 1
    return max(p['id'] for p in productos) + 1

# Ruta principal - Página de ventas
@app.route('/')
def index():
    productos = leer_inventario()
    return render_template('index.html', productos=productos)

# Ruta del dashboard de administración
@app.route('/admin')
def admin():
    categoria = request.args.get('categoria', '')
    productos = leer_inventario()
    
    # Filtrar por categoría si se especifica
    if categoria:
        productos = [p for p in productos if p['categoria'] == categoria]
    
    return render_template('admin.html', productos=productos, categoria_actual=categoria)

# Ruta para agregar producto
@app.route('/agregar', methods=['POST'])
def agregar_producto():
    try:
        nombre = request.form.get('nombre')
        precio = float(request.form.get('precio'))
        categoria = request.form.get('categoria')
        stock = int(request.form.get('stock'))
        
        # Manejar la subida de archivo
        if 'imagen' not in request.files:
            return jsonify({'error': 'No se ha seleccionado ninguna imagen'}), 400
        
        file = request.files['imagen']
        
        if file.filename == '':
            return jsonify({'error': 'No se ha seleccionado ninguna imagen'}), 400
        
        # Guardar la imagen
        imagen_filename = save_uploaded_file(file)
        if not imagen_filename:
            return jsonify({'error': 'Tipo de archivo no permitido. Use: PNG, JPG, JPEG, GIF, WEBP'}), 400
        
        if not all([nombre, precio, categoria, stock]):
            return jsonify({'error': 'Todos los campos son requeridos'}), 400
        
        nuevo_producto = {
            "id": generar_id(),
            "nombre": nombre,
            "precio": precio,
            "categoria": categoria,
            "imagen": imagen_filename,
            "stock": stock
        }
        
        productos = leer_inventario()
        productos.append(nuevo_producto)
        guardar_inventario(productos)
        
        return redirect(url_for('admin'))
    
    except ValueError:
        return jsonify({'error': 'Precio y stock deben ser números válidos'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Ruta para eliminar producto
@app.route('/eliminar/<int:id>')
def eliminar_producto(id):
    try:
        productos = leer_inventario()
        productos = [p for p in productos if p['id'] != id]
        guardar_inventario(productos)
        return redirect(url_for('admin'))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Ruta para obtener productos (API)
@app.route('/api/productos')
def api_productos():
    productos = leer_inventario()
    return jsonify(productos)

# Ruta para obtener producto por ID (API)
@app.route('/api/productos/<int:id>')
def api_producto(id):
    productos = leer_inventario()
    producto = next((p for p in productos if p['id'] == id), None)
    if producto:
        return jsonify(producto)
    return jsonify({'error': 'Producto no encontrado'}), 404

# Rutas para servir archivos estáticos
@app.route('/Estilos/<path:filename>')
def servir_estilos(filename):
    return send_from_directory('Estilos', filename)

@app.route('/Js/<path:filename>')
def servir_js(filename):
    return send_from_directory('Js', filename)

@app.route('/img/<path:filename>')
def servir_img(filename):
    return send_from_directory('img', filename)

if __name__ == '__main__':
    # Crear carpeta templates si no existe
    if not os.path.exists('templates'):
        os.makedirs('templates')
    
    inicializar_inventario()
    app.run(debug=True, port=5000)