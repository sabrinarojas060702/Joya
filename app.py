from flask import Flask, render_template, request, jsonify, redirect, url_for, send_from_directory, flash
from flask_sqlalchemy import SQLAlchemy
import os
import uuid
from datetime import datetime
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'joya_secret_key_123'

# Configuración de la base de datos SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///joya.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Modelo de Producto
class Producto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
    imagen = db.Column(db.String(200), nullable=False)
    stock = db.Column(db.Integer, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "precio": self.precio,
            "categoria": self.categoria,
            "imagen": self.imagen,
            "stock": self.stock
        }

# Filtro personalizado para Jinja2
@app.template_filter('valor_total_inventario')
def valor_total_inventario(productos):
    """Calcula el valor total del inventario"""
    return sum(p.precio * p.stock for p in productos)

# Configuración de carpetas
app.template_folder = 'templates'
app.config['UPLOAD_FOLDER'] = 'img'
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB máximo
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_uploaded_file(file):
    if file and allowed_file(file.filename):
        original_filename = secure_filename(file.filename)
        filename_parts = original_filename.rsplit('.', 1)
        unique_filename = f"{filename_parts[0]}_{uuid.uuid4().hex[:8]}.{filename_parts[1]}"
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(file_path)
        return unique_filename
    return None

# Ruta principal - Página de ventas
@app.route('/')
def index():
    productos = Producto.query.all()
    return render_template('index.html', productos=productos)

# Ruta del dashboard de administración
@app.route('/admin')
def admin():
    categoria = request.args.get('categoria', '')
    if categoria:
        productos = Producto.query.filter_by(categoria=categoria).all()
    else:
        productos = Producto.query.all()
    
    return render_template('admin.html', productos=productos, categoria_actual=categoria)

# Ruta para agregar producto
@app.route('/agregar', methods=['POST'])
def agregar_producto():
    try:
        nombre = request.form.get('nombre')
        precio = float(request.form.get('precio'))
        categoria = request.form.get('categoria')
        stock = int(request.form.get('stock'))
        
        if 'imagen' not in request.files:
            return jsonify({'error': 'No se ha seleccionado ninguna imagen'}), 400
        
        file = request.files['imagen']
        if file.filename == '':
            return jsonify({'error': 'No se ha seleccionado ninguna imagen'}), 400
        
        imagen_filename = save_uploaded_file(file)
        if not imagen_filename:
            return jsonify({'error': 'Tipo de archivo no permitido'}), 400
        
        nuevo_producto = Producto(
            nombre=nombre,
            precio=precio,
            categoria=categoria,
            imagen=imagen_filename,
            stock=stock
        )
        
        db.session.add(nuevo_producto)
        db.session.commit()
        
        flash('¡Producto agregado con éxito!', 'success')
        return redirect(url_for('admin'))

    except ValueError:
        return jsonify({'error': 'Precio y stock deben ser números válidos'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Ruta para eliminar producto
@app.route('/eliminar/<int:id>')
def eliminar_producto(id):
    try:
        producto = Producto.query.get_or_404(id)
        db.session.delete(producto)
        db.session.commit()
        flash('Producto eliminado correctamente', 'info')
        return redirect(url_for('admin'))
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Ruta para obtener productos (API)
@app.route('/api/productos')
def api_productos():
    productos = Producto.query.all()
    return jsonify([p.to_dict() for p in productos])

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
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)