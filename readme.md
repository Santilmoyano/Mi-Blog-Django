# Mi Blog -

## Descripción

Mi Blog es una aplicación web desarrollada con Django que permite a los usuarios registrarse, iniciar sesión y compartir publicaciones con otros visitantes.

Los usuarios pueden crear publicaciones con título, contenido e imágenes. Cada publicación queda asociada a su autor, quien tiene permisos para editarla o eliminarla. Las publicaciones son visibles públicamente, incluso para visitantes que no tienen una cuenta.

El proyecto busca implementar las principales funcionalidades de un blog mediante el uso del framework Django y su sistema de autenticación nativo.

## Tecnologías utilizadas

- **Python** 
- **Django** 
- **HTML5** 
- **CSS3** 
- **SQLite** 
- **Pillow** 

## Funcionalidades principales

- Registro de nuevos usuarios.
- Inicio y cierre de sesión mediante la autenticación nativa de Django.
- Perfil individual para cada usuario.
- Modificación de avatar.
- Cambio de contraseña.
- Creación de publicaciones con título, contenido e imágenes.
- Visualización pública de las publicaciones.
- Edición y eliminación de publicaciones propias.
- Restricción de acceso a las operaciones de creación, edición y eliminación para usuarios no autenticados.
- Panel administrativo de Django para gestionar usuarios y publicaciones.

## Instalación y ejecución

Para ejecutar el proyecto localmente, seguí los siguientes pasos.

### 1. Clonar el repositorio

```bash
git clone https://github.com/Santilmoyano/Mi-Blog-Django.git
```

Ingresar a la carpeta del proyecto:

```bash
cd mi_blog_proyecto
```

### 2. Crear el entorno virtual

```bash
python -m venv venv
```

### 3. Activar el entorno virtual

En Windows (PowerShell):

```powershell
.\venv\Scripts\Activate
```

En Linux o macOS:

```bash
source venv/bin/activate
```

### 4. Instalar las dependencias

Con el entorno virtual activado, ejecutar:

```bash
pip install -r requirements.txt
```

### 5. Ejecutar las migraciones

El repositorio no incluye el archivo de base de datos `db.sqlite3`, por lo tanto, cada usuario debe generar su propia base de datos mediante las migraciones de Django.

Ejecutar:

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Crear un superusuario

Este paso es opcional y permite acceder al panel administrativo de Django.

```bash
python manage.py createsuperuser
```

Seguir las instrucciones de la terminal para configurar el nombre de usuario, correo electrónico y contraseña.

### 7. Iniciar el servidor

```bash
python manage.py runserver
```

Abrir el navegador y acceder a:

**Aplicación:** http://127.0.0.1:8000/

**Panel administrativo:** http://127.0.0.1:8000/admin/

## Consideraciones del desarrollo

Durante el desarrollo del proyecto se dio prioridad a la implementación de las funcionalidades y la lógica de funcionamiento por encima de la estética y el diseño visual del blog.

El objetivo principal fue practicar y aplicar conceptos de desarrollo backend, manejo de modelos, relaciones entre usuarios y publicaciones, formularios, autenticación y operaciones CRUD.

La base de datos `db.sqlite3` está excluida del repositorio mediante `.gitignore`. Por este motivo, es necesario seguir las instrucciones de instalación y ejecutar las migraciones para generar una base de datos local propia.

Las imágenes cargadas por los usuarios tampoco están incluidas en el repositorio, ya que se almacenan en la carpeta `media/` local.

## Autor

**Santiago Lindor Moyano**


