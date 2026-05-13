import json

with open('inventario.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print('=== INVENTARIO ACTUAL ===')
print(f'Total productos: {len(data)}')
print('\nProductos por categoría:')

categorias = {}
for producto in data:
    cat = producto['categoria']
    categorias[cat] = categorias.get(cat, 0) + 1

for categoria, count in categorias.items():
    print(f'  {categoria}: {count} productos')
    
print('\n=== DETALLE DE PRODUCTOS ===')
for producto in data:
    print(f"ID: {producto['id']}, Nombre: {producto['nombre']}, Categoría: {producto['categoria']}, Precio: ${producto['precio']}, Stock: {producto['stock']}")