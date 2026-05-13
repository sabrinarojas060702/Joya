#!/usr/bin/env python3
"""
Script de prueba para verificar el funcionamiento del filtrado por categorías
"""

import json

# Cargar el inventario
with open('inventario.json', 'r', encoding='utf-8') as f:
    inventario = json.load(f)

print("=== PRUEBA DE CATEGORÍAS ===")
print(f"Total de productos: {len(inventario)}")

# Contar productos por categoría
categorias = {}
for producto in inventario:
    categoria = producto['categoria']
    if categoria not in categorias:
        categorias[categoria] = []
    categorias[categoria].append(producto)

print("\nProductos por categoría:")
for categoria, productos in categorias.items():
    print(f"- {categoria}: {len(productos)} productos")
    for p in productos:
        print(f"  • {p['nombre']} (ID: {p['id']}, Stock: {p['stock']}, Precio: ${p['precio']})")

print("\n=== URLs DE PRUEBA ===")
print("1. Dashboard completo: http://localhost:5000/admin")
print("2. Anillos: http://localhost:5000/admin?categoria=Anillo")
print("3. Aretes: http://localhost:5000/admin?categoria=Aretes")
print("4. Dijes: http://localhost:5000/admin?categoria=Dijes")
print("5. Tobilleras: http://localhost:5000/admin?categoria=Tobilleras")
print("6. Gargantilla: http://localhost:5000/admin?categoria=Gargantilla")
print("7. Esclavas: http://localhost:5000/admin?categoria=Esclavas")

print("\n=== INSTRUCCIONES ===")
print("1. Asegúrate de que el servidor Flask esté corriendo")
print("2. Abre las URLs en tu navegador")
print("3. Haz clic en las categorías del sidebar para filtrar")
print("4. Verifica que solo se muestren los productos de la categoría seleccionada")