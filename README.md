# AcademiGestor - Plataforma de Gestión Académica

## 📋 Descripción del Proyecto

**AcademiGestor** es una plataforma web desarrollada en Django para la gestión eficiente de tareas académicas. Esta aplicación permite a los usuarios crear, organizar, completar y eliminar tareas académicas, con un enfoque en la experiencia de usuario y el diseño minimalista académico.

El sistema está diseñado específicamente para estudiantes y profesionales académicos, proporcionando una plataforma moderna y profesional para la gestión de tareas y actividades relacionadas con estudios y proyectos académicos.

## ✨ Características Principales

- **Autenticación de Usuarios**: Sistema completo de registro e inicio de sesión
- **Gestión de Tareas**: Crear, editar, completar y eliminar tareas académicas
- **Clasificación de Importancia**: Marcar tareas como importantes
- **Seguimiento de Estado**: Distinción entre tareas pendientes y finalizadas
- **Interfaz Minimalista**: Diseño académico elegante con colores suaves y layouts limpios
- **Responsive Design**: Adaptable a diferentes tamaños de pantalla
- **Seguridad**: Autenticación requerida para acceder a las funcionalidades principales

## 🛠️ Tecnologías Utilizadas

- **Backend**: Django 5.1.1
- **Frontend**: HTML5, CSS3, Bootstrap 5.3.3
- **Base de Datos**: SQLite3
- **Fuentes**: Google Fonts (Inter, Crimson Text)
- **Python**: 3.x

## 📦 Requisitos Previos

Antes de instalar el proyecto, asegúrese de tener instalado:

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git (opcional, para clonar el repositorio)

## 🚀 Instalación y Configuración

### 1. Clonar o descargar el proyecto

```bash
# Si tiene el proyecto en un repositorio Git
git clone <url-del-repositorio>

# O simplemente navegue a la carpeta del proyecto
cd Nuevo
```

### 2. Crear un entorno virtual (recomendado)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Realizar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crear un superusuario (opcional, para acceder al panel de administración)

```bash
python manage.py createsuperuser
```

### 6. Ejecutar el servidor de desarrollo

```bash
python manage.py runserver
```

El proyecto estará disponible en: `http://127.0.0.1:8000/`

## 📁 Estructura del Proyecto

```
Nuevo/
│
├── academigestor/          # Configuración principal del proyecto Django
│   ├── __init__.py
│   ├── settings.py         # Configuración del proyecto
│   ├── urls.py            # URLs principales
│   ├── wsgi.py
│   └── asgi.py
│
├── gestor/                 # Aplicación principal (Gestor Académico)
│   ├── __init__.py
│   ├── admin.py           # Configuración del panel de administración
│   ├── apps.py            # Configuración de la aplicación
│   ├── forms.py           # Formularios de la aplicación
│   ├── models.py          # Modelos de datos
│   ├── views.py           # Vistas de la aplicación
│   ├── tests.py           # Pruebas unitarias
│   │
│   └── templates/         # Plantillas HTML
│       ├── base.html              # Plantilla base
│       ├── inicio.html            # Página de inicio
│       ├── acceso.html            # Formulario de login
│       ├── crear_cuenta.html      # Formulario de registro
│       ├── tareas.html            # Lista de tareas
│       ├── nueva_tarea.html       # Crear nueva tarea
│       └── detalle_tarea.html     # Detalle y edición de tarea
│
├── db.sqlite3             # Base de datos SQLite
├── manage.py              # Script de administración de Django
├── requirements.txt       # Dependencias del proyecto
└── README.md              # Este archivo
```

## 🎯 Funcionalidades Detalladas

### Autenticación
- **Crear Cuenta**: Los usuarios pueden crear una cuenta con nombre de usuario y contraseña
- **Acceso**: Inicio de sesión seguro al sistema con autenticación
- **Salir**: Función para cerrar la sesión actual

### Gestión de Tareas
- **Crear Tarea**: Formulario para crear nuevas tareas académicas con título, descripción y marca de importancia
- **Listar Tareas**: Visualización de tareas pendientes y finalizadas
- **Detalle de Tarea**: Vista detallada con opciones de edición
- **Editar Tarea**: Modificar título, descripción y estado de importancia
- **Completar Tarea**: Marcar tareas como completadas con fecha y hora
- **Eliminar Tarea**: Eliminación permanente de tareas

### Características Adicionales
- **Tareas Importantes**: Sistema de marcado para priorizar tareas
- **Filtrado**: Separación entre tareas pendientes y finalizadas
- **Información de Usuario**: Cada tarea está asociada a su creador
- **Fechas y Horas**: Registro automático de creación y finalización

## 🎨 Diseño y Estilo

El proyecto utiliza un diseño académico minimalista con las siguientes características:

- **Paleta de Colores**: Tonos azules suaves y grises claros (primario: #6B9BD1, secundario: #8FB4D3)
- **Tipografía**: Fuentes elegantes (Inter para texto general, Crimson Text para títulos)
- **Layout Limpio**: Diseño minimalista con espaciado adecuado
- **Responsive**: Adaptable a dispositivos móviles, tablets y escritorio
- **Efectos Visuales**: Transiciones suaves y sombras sutiles

## 🔐 Seguridad

- Autenticación requerida para operaciones sensibles
- Protección CSRF en todos los formularios
- Validación de datos en el servidor
- Asociación de tareas con usuarios (cada usuario solo ve sus propias tareas)

## 📝 Modelo de Datos

### Tarea
- `titulo`: Título de la tarea (CharField, max_length=100)
- `descripcion`: Descripción detallada (TextField, opcional)
- `creada`: Fecha y hora de creación (DateTimeField, automático)
- `fecha_completada`: Fecha y hora de finalización (DateTimeField, opcional)
- `importante`: Marca de importancia (BooleanField, default=False)
- `usuario`: Usuario propietario (ForeignKey a User)

## 🧪 Pruebas

Para ejecutar las pruebas del proyecto:

```bash
python manage.py test
```

## 👨‍💼 Panel de Administración

Acceda al panel de administración de Django en:
```
http://127.0.0.1:8000/admin/
```

Utilice las credenciales del superusuario creado anteriormente.

## 📄 Licencia

Este proyecto es de uso académico y educativo.

## 👤 Autor

Desarrollado para gestión académica y educativa.

## 📞 Soporte

Para consultas o problemas, por favor contacte al administrador del sistema.

---

**Versión**: 2.0.0  
**Última actualización**: 2024
