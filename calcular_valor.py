import json

with open('inventario.json', 'r', encoding='utf-8') as f:
    productos = json.load(f)

print('=== CÁLCULO DEL VALOR TOTAL ===')
print(f'Número de productos: {len(productos)}')

# Método incorrecto (actual)
suma_precios = sum(p['precio'] for p in productos)
suma_stock = sum(p['stock'] for p in productos)
incorrecto = suma_precios * suma_stock
print(f'Suma de precios: ${suma_precios}')
print(f'Suma de stock: {suma_stock}')
print(f'Cálculo incorrecto (precio_total × stock_total): ${incorrecto}')

# Método correcto
valor_total = sum(p['precio'] * p['stock'] for p in productos)
print(f'Cálculo correcto (suma de precio×stock por producto): ${valor_total}')

print('\n=== DETALLE POR PRODUCTO ===')
for p in productos:
    valor_producto = p['precio'] * p['stock']
    print(f"{p['nombre']}: ${p['precio']} × {p['stock']} = ${valor_producto}")