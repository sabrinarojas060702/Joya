# Sistema de Gestión para Joyería

Sistema web completo para una joyería con backend en Flask y frontend dinámico.

## Estructura del Proyecto

```
Joya/
├── app.py                    # Aplicación Flask principal
├── inventario.json          # Base de datos JSON de productos
├── requirements.txt         # Dependencias de Python
├── README.md               # Este archivo
├── templates/              # Plantillas HTML
│   ├── index.html          # Página principal de ventas
│   └── admin.html          # Dashboard de administración
├── Estilos/                # Archivos CSS
│   ├── style.css          # Estilos para la página principal
│   └── style_admin.css    # Estilos para el dashboard
├── Js/                    # Archivos JavaScript
│   └── script.js          # Scripts para interactividad
└── img/                   # Imágenes de productos
```

## Requisitos

- Python 3.7 o superior
- Flask

## Instalación

1. Clonar o descargar el proyecto
2. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Ejecución

1. Navegar a la carpeta del proyecto:
   ```bash
   cd Joya
   ```

2. Ejecutar la aplicación Flask:
   ```bash
   python app.py
   ```

3. Abrir el navegador en:
   - Página principal: http://localhost:5000/
   - Dashboard de administración: http://localhost:5000/admin

## Funcionalidades

### Página Principal (index.html)
- Muestra todos los productos del inventario
- Diseño responsive y atractivo
- Productos organizados por categorías
- Información dinámica de precios y stock

### Dashboard de Administración (admin.html)
- **Agregar productos**: Formulario para añadir nuevos productos al inventario
- **Eliminar productos**: Botón para eliminar productos existentes
- **Visualización de inventario**: Tabla con todos los productos
- **Resumen de inventario**: Estadísticas de valor total y stock

### Backend (app.py)
- **Rutas principales**:
  - `/`: Página principal de ventas
  - `/admin`: Dashboard de administración
  - `/agregar`: Endpoint para agregar productos (POST)
  - `/eliminar/<id>`: Endpoint para eliminar productos
  - `/api/productos`: API para obtener todos los productos
  - `/api/productos/<id>`: API para obtener un producto específico

- **Gestión de datos**:
  - Almacenamiento en archivo JSON (`inventario.json`)
  - IDs autoincrementales
  - Validación de datos de entrada

## Formato de Productos

Cada producto en el inventario sigue este formato:

```json
{
  "id": 1,
  "nombre": "Anillo Aurora",
  "precio": 100.0,
  "categoria": "Anillo",
  "imagen": "an.jpeg",
  "stock": 10
}
```

### Categorías disponibles:
- Anillo
- Aretes
- Dijes
- Tobilleras
- Gargantilla
- Esclavas

## Uso del Sistema

1. **Agregar un producto**:
   - Ir a http://localhost:5000/admin
   - Completar el formulario con los datos del producto
   - Hacer clic en "Agregar Producto"

2. **Eliminar un producto**:
   - En la tabla de productos del dashboard
   - Hacer clic en "Eliminar" junto al producto deseado
   - Confirmar la eliminación

3. **Ver productos en la tienda**:
   - Ir a http://localhost:5000/
   - Los productos agregados aparecerán automáticamente

## Características Técnicas

- **Backend**: Flask con Python
- **Frontend**: HTML5, CSS3, JavaScript
- **Base de datos**: JSON file (sin necesidad de servidor de base de datos)
- **Templates**: Jinja2 para renderizado dinámico
- **Arquitectura**: MVC (Modelo-Vista-Controlador)
- **Responsive**: Diseño adaptativo para móviles y desktop

## Personalización

1. **Imágenes**: Agregar nuevas imágenes en la carpeta `img/`
2. **Estilos**: Modificar archivos en `Estilos/`
3. **Categorías**: Actualizar el select en `templates/admin.html`
4. **Datos iniciales**: Modificar la función `inicializar_inventario()` en `app.py`

## Solución de Problemas

- **Error "ModuleNotFoundError: No module named 'flask'"**:
  ```bash
  pip install flask
  ```

- **Error al cargar imágenes**: Verificar que los nombres de archivo en el inventario coincidan con los archivos en `img/`

- **Puerto en uso**: Cambiar el puerto en `app.py`:
  ```python
  app.run(debug=True, port=5001)  # Cambiar 5000 por otro puerto
  ```

## Licencia

Proyecto desarrollado para fines educativos y demostrativos.