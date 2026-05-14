import json
import os
from app import app, db, Producto

def migrate():
    # Cargar datos del JSON
    if not os.path.exists('inventario.json'):
        print("No se encontró inventario.json")
        return

    with open('inventario.json', 'r', encoding='utf-8') as f:
        productos_json = json.load(f)

    with app.app_context():
        # Crear tablas si no existen
        db.create_all()

        # Verificar si ya hay datos para evitar duplicados
        if Producto.query.first():
            print("La base de datos ya contiene productos. Abortando migración para evitar duplicados.")
            return

        print(f"Migrando {len(productos_json)} productos...")
        
        for p in productos_json:
            nuevo_producto = Producto(
                nombre=p['nombre'],
                precio=p['precio'],
                categoria=p['categoria'],
                imagen=p['imagen'],
                stock=p['stock']
            )
            db.session.add(nuevo_producto)
        
        db.session.commit()
        print("Migración completada con éxito.")

if __name__ == '__main__':
    migrate()
