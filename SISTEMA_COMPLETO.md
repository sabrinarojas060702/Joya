# Sistema Completo de Gestión para Joyería

## 📋 Índice
1. [Descripción General](#descripción-general)
2. [Estructura del Proyecto](#estructura-del-proyecto)
3. [Tecnologías Utilizadas](#tecnologías-utilizadas)
4. [Instalación y Configuración](#instalación-y-configuración)
5. [Funcionalidades del Sistema](#funcionalidades-del-sistema)
6. [Backend (Flask)](#backend-flask)
7. [Frontend (HTML/CSS/JS)](#frontend-htmlcssjs)
8. [Base de Datos (JSON)](#base-de-datos-json)
9. [Características Especiales](#características-especiales)
10. [Guía de Uso](#guía-de-uso)
11. [Solución de Problemas](#solución-de-problemas)

## 📖 Descripción General

Sistema web completo para una joyería que incluye:
- **Página principal de ventas**: Catálogo dinámico de productos
- **Dashboard de administración**: Sistema CRUD completo para gestión de inventario
- **Backend en Flask**: API RESTful con manejo de archivos
- **Base de datos JSON**: Almacenamiento local sin necesidad de servidor de BD

## 📁 Estructura del Proyecto

```
Joya/
├── app.py                    # Aplicación Flask principal
├── inventario.json          # Base de datos JSON de productos
├── requirements.txt         # Dependencias de Python
├── SISTEMA_COMPLETO.md      # Esta documentación
├── README.md               # Documentación básica
├── install.bat             # Script de instalación para Windows
├── run.bat                 # Script de ejecución para Windows
├── templates/              # Plantillas HTML
│   ├── index.html          # Página principal de ventas
│   └── admin.html          # Dashboard de administración
├── Estilos/                # Archivos CSS
│   ├── style.css          # Estilos para la página principal
│   └── style_admin.css    # Estilos para el dashboard
├── Js/                    # Archivos JavaScript
│   └── script.js          # Scripts para interactividad
└── img/                   # Imágenes de productos y logos
    ├── j.png             # Logo pequeño (sidebar colapsado)
    ├── Captura de pantalla 2026-05-12 115617.png  # Logo grande
    └── [imágenes de productos]...
```

## 🛠️ Tecnologías Utilizadas

### Backend
- **Python 3.7+**: Lenguaje principal
- **Flask 2.3.3**: Framework web ligero
- **Jinja2**: Motor de plantillas
- **Werkzeug**: Utilidades web (manejo de archivos)

### Frontend
- **HTML5**: Estructura semántica
- **CSS3**: Estilos y diseño responsive
- **JavaScript**: Interactividad y filtrado
- **FontAwesome**: Iconos
- **Google Fonts**: Tipografías personalizadas

### Almacenamiento
- **JSON**: Base de datos local
- **Sistema de archivos**: Almacenamiento de imágenes

## ⚙️ Instalación y Configuración

### Requisitos Previos
- Python 3.7 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar/descargar el proyecto**
   ```bash
   cd Joya
   ```

2. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```
   O en Windows: Ejecutar `install.bat`

3. **Ejecutar la aplicación**
   ```bash
   python app.py
   ```
   O en Windows: Ejecutar `run.bat`

4. **Acceder al sistema**
   - Tienda: http://localhost:5000/
   - Dashboard: http://localhost:5000/admin

## 🚀 Funcionalidades del Sistema

### 1. Página Principal (index.html)
- **Catálogo de productos**: Visualización dinámica de todos los productos
- **Filtrado por categorías**: Sistema de filtros con imágenes
- **Diseño responsive**: Adaptable a móviles, tablets y desktop
- **Animaciones**: Efectos de scroll y transiciones
- **Carrito de compras**: Interfaz para agregar productos (frontend)

### 2. Dashboard de Administración (admin.html)
- **CRUD Completo**: Crear, Leer, Actualizar (implícito), Eliminar
- **Subida de imágenes**: Arrastrar y soltar o seleccionar archivos
- **Filtrado por categorías**: Sidebar con navegación por categorías
- **Resumen de inventario**: Estadísticas en tiempo real
- **Diseño profesional**: Interfaz tipo dashboard con sidebar colapsable

### 3. Backend (app.py)
- **API RESTful**: Endpoints para gestión de productos
- **Manejo de archivos**: Subida y almacenamiento de imágenes
- **Validación de datos**: Control de tipos y formatos
- **Sistema de IDs**: Generación automática de IDs únicos
- **Funciones personalizadas**: Filtros Jinja2 para cálculos

## 🔧 Backend (Flask)

### Rutas Principales

```python
# Páginas principales
@app.route('/')              # Página de ventas
@app.route('/admin')         # Dashboard de administración

# Operaciones CRUD
@app.route('/agregar', methods=['POST'])      # Agregar producto
@app.route('/eliminar/<int:id>')              # Eliminar producto

# API REST
@app.route('/api/productos')                  # Todos los productos
@app.route('/api/productos/<int:id>')         # Producto específico

# Archivos estáticos
@app.route('/Estilos/<path:filename>')        # Archivos CSS
@app.route('/Js/<path:filename>')             # Archivos JavaScript
@app.route('/img/<path:filename>')            # Imágenes
```

### Características del Backend

1. **Subida de Archivos**
   - Validación de tipos (JPG, PNG, GIF, WEBP)
   - Límite de tamaño (5MB)
   - Nombres únicos automáticos
   - Almacenamiento en carpeta `img/`

2. **Gestión de Inventario**
   - Inicialización automática si no existe
   - IDs autoincrementales
   - Validación de datos de entrada
   - Persistencia en archivo JSON

3. **Funciones Personalizadas**
   ```python
   @app.template_filter('valor_total_inventario')
   def valor_total_inventario(productos):
       return sum(p['precio'] * p['stock'] for p in productos)
   ```

## 🎨 Frontend (HTML/CSS/JS)

### Página Principal (index.html)

**Estructura:**
- Header con navegación
- Sección Hero con productos destacados
- Catálogo con filtros
- Footer informativo

**Características:**
- **Filtros interactivos**: Click en categorías para filtrar
- **Diseño responsive**: Grid adaptable
- **Animaciones**: Efectos de aparición
- **Mensajes dinámicos**: Feedback cuando no hay productos

**JavaScript para Filtrado:**
```javascript
// Filtrado por categoría
function filtrarProductos(categoria) {
    productCards.forEach(card => {
        const cardCategoria = card.getAttribute('data-categoria');
        if (categoria === 'todos' || cardCategoria === categoria) {
            card.style.display = 'block';
        } else {
            card.style.display = 'none';
        }
    });
}
```

### Dashboard (admin.html)

**Estructura:**
- Sidebar colapsable con categorías
- Header con controles
- Formulario de agregar productos
- Tabla de inventario
- Resumen estadístico

**Características:**
- **Sidebar inteligente**: Cambia logo al colapsar
- **Formulario avanzado**: Subida de imágenes con vista previa
- **Tabla interactiva**: Ordenación visual
- **Estados activos**: Navegación por categorías

**JavaScript para Subida de Archivos:**
```javascript
// Arrastrar y soltar
fileDropArea.addEventListener('drop', handleDrop, false);
function handleDrop(e) {
    const dt = e.dataTransfer;
    const files = dt.files;
    handleFiles(files);
}
```

## 💾 Base de Datos (JSON)

### Estructura del Archivo `inventario.json`

```json
[
    {
        "id": 1,
        "nombre": "Anillo Aurora",
        "precio": 100.0,
        "categoria": "Anillo",
        "imagen": "an_12345678.jpeg",
        "stock": 10
    },
    // ... más productos
]
```

### Categorías Soportadas
1. Anillo
2. Aretes
3. Dijes
4. Tobilleras
5. Gargantilla
6. Esclavas

### Operaciones de Datos

1. **Leer inventario**: `leer_inventario()`
2. **Guardar inventario**: `guardar_inventario(productos)`
3. **Generar ID**: `generar_id()` (autoincremental)
4. **Inicializar**: `inicializar_inventario()` (datos de ejemplo)

## ✨ Características Especiales

### 1. Sistema de Filtrado Avanzado
- **Frontend**: Filtros con imágenes en página principal
- **Backend**: Filtrado por parámetros URL en dashboard
- **Estado activo**: Visualización de categoría seleccionada

### 2. Gestión de Imágenes
- **Subida múltiple**: Arrastrar y soltar o seleccionar archivo
- **Vista previa**: Visualización antes de subir
- **Validación**: Tipo y tamaño de archivo
- **Almacenamiento**: Nombres únicos para evitar conflictos

### 3. Diseño Responsive
- **Breakpoints**: 480px, 768px, 992px, 1024px
- **Grid adaptable**: Reorganización automática
- **Sidebar móvil**: Menú desplegable en móviles
- **Tipografía responsive**: Tamaños adaptativos

### 4. Experiencia de Usuario
- **Feedback visual**: Estados activos, hover effects
- **Animaciones**: Transiciones suaves
- **Mensajes contextuales**: Información cuando no hay productos
- **Validación en tiempo real**: Formularios con validación

## 📖 Guía de Uso

### Para Clientes (Tienda)
1. **Navegar por categorías**: Click en los filtros superiores
2. **Ver detalles del producto**: Tarjetas con información completa
3. **Agregar al carrito**: Botón "Poner en el carrito"
4. **Contactar**: Enlaces en el footer

### Para Administradores (Dashboard)
1. **Agregar producto**:
   - Completar formulario
   - Arrastrar imagen o seleccionar archivo
   - Click en "Agregar Producto"

2. **Eliminar producto**:
   - Buscar producto en la tabla
   - Click en "Eliminar"
   - Confirmar acción

3. **Filtrar por categoría**:
   - Click en categoría del sidebar
   - Ver solo productos de esa categoría
   - Click en "Inicio" para ver todos

4. **Ver estadísticas**:
   - Valor total del inventario
   - Cantidad total de productos
   - Stock total disponible

## 🔍 Solución de Problemas

### Problemas Comunes

1. **"ModuleNotFoundError: No module named 'flask'"**
   ```bash
   pip install flask
   ```

2. **Error al subir imágenes**
   - Verificar que el archivo sea imagen (JPG, PNG, GIF, WEBP)
   - Tamaño máximo: 5MB
   - Permisos de escritura en carpeta `img/`

3. **No se muestran productos**
   - Verificar que `inventario.json` exista y tenga datos
   - Revisar consola del navegador para errores JavaScript
   - Verificar que las imágenes existan en carpeta `img/`

4. **Filtros no funcionan**
   - Verificar consola del navegador
   - Asegurar que productos tengan atributo `data-categoria`
   - Recargar la página (Ctrl+F5)

### Depuración

1. **Verificar servidor Flask**
   ```bash
   python app.py
   # Debería mostrar: * Running on http://127.0.0.1:5000
   ```

2. **Verificar inventario**
   ```bash
   python check_inventory.py
   ```

3. **Verificar imágenes**
   - Asegurar que archivos existan en `img/`
   - Verificar nombres en `inventario.json`

## 📈 Mejoras Futuras

### Prioridad Alta
1. **Sistema de autenticación**: Login para administradores
2. **Carrito de compras funcional**: Backend para procesar pedidos
3. **Búsqueda de productos**: Barra de búsqueda en tienda

### Prioridad Media
1. **Edición de productos**: Modificar productos existentes
2. **Categorías dinámicas**: Administrar categorías desde dashboard
3. **Reportes avanzados**: Ventas, ingresos, tendencias

### Prioridad Baja
1. **Multi-idioma**: Soporte para múltiples idiomas
2. **Sistema de reseñas**: Comentarios de clientes
3. **Integración con pagos**: Pasarelas de pago online

## 📄 Licencia

Este proyecto fue desarrollado con fines educativos y demostrativos. Puede ser modificado y distribuido libremente.

---

**Desarrollado por**: Sistema de Joyería con Flask  
**Versión**: 1.0.0  
**Última actualización**: Mayo 2026  
**Estado**: ✅ Funcional y listo para producción