# Blog Django - Entrega final

Blog web desarrollado con Django como proyecto final del curso. Integra
publicaciones con imágenes, búsqueda, perfiles de usuario, autenticación y
operaciones CRUD protegidas.

## Repositorio y autora

- Repositorio público: [ch-entrega-final-12](https://github.com/gcostaclases/ch-entrega-final-12)
- Autora: [@gcostaclases](https://github.com/gcostaclases)

## Tecnologías y versiones

- Python **3.12 o superior**. El entorno de desarrollo se verificó con Python
  **3.15.2**. Django 6.1.3 requiere Python >= 3.12.
- Django 6.1.3
- Pillow 13.0.0, para procesar imágenes
- python-decouple 3.8, para leer la configuración desde `.env`
- SQLite, base de datos configurada por Django
- HTML5, CSS3 y JavaScript

Las dependencias están detalladas en `requirements.txt`.

## Diseño visual

En el curso se mostró cómo crear un blog a partir de una plantilla de Bootstrap,
como Clean Blog. Para esta entrega elegí no basarme en una plantilla
prediseñada: desarrollé un diseño propio para el sitio, inspirado en los
criterios y recursos visuales trabajados en clase.

## Funcionalidades

### Publicaciones

- Listar y consultar publicaciones desde la interfaz web.
- Crear, editar y eliminar publicaciones.
- Asignar estado a cada publicación: borrador, publicada o archivada.
- Cargar una imagen destacada opcional. Si no se carga una, se utiliza una
  imagen predeterminada.
- Mostrar en el listado solo publicaciones con estado `publicado`.
- Ordenar el listado desde la más reciente a la más antigua.
- Buscar por título o contenido; la búsqueda se aplica únicamente a las
  publicaciones publicadas.
- Limpiar la búsqueda y volver al listado completo.
- Mostrar estados vacíos cuando no hay publicaciones o no hay coincidencias.

### Usuarios y perfiles

- Registrar usuarios, iniciar sesión y cerrar sesión.
- Crear automáticamente un perfil al registrar una cuenta.
- Consultar y editar biografía, enlace web y avatar opcional.
- Cambiar la contraseña.
- Mostrar mensajes de confirmación o atención después de las operaciones.

### Acceso y permisos

- El listado y el detalle de publicaciones son públicos.
- Crear publicaciones y editar el perfil requiere iniciar sesión.
- Editar o eliminar una publicación requiere iniciar sesión y ser su autor.
- El panel de administración está disponible para usuarios con permisos de staff.

## Estructura del proyecto

```text
blog_django/
├── accounts/
│   ├── migrations/
│   ├── templates/accounts/
│   ├── tests.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── blog_project/
│   ├── settings.py
│   ├── urls.py
│   └── views.py
├── posts/
│   ├── migrations/
│   ├── static/posts/img/
│   ├── templates/posts/
│   ├── tests.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── static/project/
│   ├── css/
│   ├── img/
│   └── js/
├── templates/project/
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

La base de datos SQLite (`db.sqlite3`) y los archivos subidos a `media/` no se
incluyen en el repositorio. La base se crea al ejecutar las migraciones y las
carpetas de imágenes se generan al subir archivos.

## Instalación y ejecución

Los siguientes pasos parten de una terminal abierta en la carpeta donde querés
guardar el proyecto.

### 1. Clonar el repositorio

```bash
git clone https://github.com/gcostaclases/ch-entrega-final-12.git
cd ch-entrega-final-12
```

### 2. Crear y activar el entorno virtual

Usá una instalación de Python 3.12 o superior. En este proyecto se verificó
Python 3.15.2.

**Windows (PowerShell):**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Si querés usar otra versión instalada, reemplazá `3.12` por esa versión,
siempre que sea 3.12 o superior.

**macOS o Linux:**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Confirmá qué intérprete quedó activo:

```bash
python --version
```

### 3. Configurar las variables de entorno

El proyecto utiliza `python-decouple` para leer `SECRET_KEY` y `DEBUG` desde un
archivo `.env`. Crealo a partir de la plantilla:

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**macOS o Linux:**

```bash
cp .env.example .env
```

Generá una clave local:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Reemplazá el valor de ejemplo de `SECRET_KEY` en `.env` por la clave generada.
Para desarrollo local, mantené `DEBUG=True`. No compartas ni subas el archivo
`.env`; está excluido por `.gitignore`.

### 4. Instalar las dependencias

Con el entorno virtual activado:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Crear la base de datos

```bash
python manage.py migrate
```

Esto crea `db.sqlite3` y aplica las migraciones incluidas en `accounts` y
`posts`.

### 6. Crear un usuario administrador (opcional)

Para acceder al panel de administración:

```bash
python manage.py createsuperuser
```

Seguí las instrucciones de la terminal para definir el nombre de usuario y la
contraseña. No hay credenciales de prueba guardadas en el proyecto.

### 7. Iniciar el servidor

```bash
python manage.py runserver
```

Abrí [http://127.0.0.1:8000/](http://127.0.0.1:8000/) en el navegador. Para
detener el servidor, usá `Ctrl+C` en la terminal.

### 8. Ejecutar las pruebas (opcional)

```bash
python manage.py test
```

## Rutas principales

| Ruta | Función | Acceso |
| --- | --- | --- |
| `/` | Página de inicio | Público |
| `/acerca/` | Información del proyecto | Público |
| `/posts/` | Listado, búsqueda y limpieza de búsqueda | Público |
| `/posts/autores/` | Listado de autores | Público |
| `/posts/<slug>/` | Detalle de una publicación | Público |
| `/posts/crear/` | Crear una publicación | Requiere iniciar sesión |
| `/posts/<slug>/editar/` | Editar una publicación | Requiere iniciar sesión y ser autor |
| `/posts/<slug>/eliminar/` | Eliminar una publicación | Requiere iniciar sesión y ser autor |
| `/accounts/registro/` | Crear una cuenta | Público |
| `/accounts/login/` | Iniciar sesión | Público |
| `/accounts/logout/` | Cerrar sesión | Usuario autenticado |
| `/accounts/perfil/` | Consultar el perfil | Requiere iniciar sesión |
| `/accounts/perfil/editar/` | Editar el perfil | Requiere iniciar sesión |
| `/accounts/password/cambiar/` | Cambiar la contraseña | Requiere iniciar sesión |
| `/admin/` | Administración de Django | Usuario staff |

## Flujo sugerido para probar el blog

1. Abrí `/accounts/registro/` y creá una cuenta.
2. Iniciá sesión desde `/accounts/login/`.
3. En el menú de cuenta, entrá a **Editar perfil** para completar la biografía,
   el enlace web o subir un avatar.
4. Desde el listado, elegí **Crear post**.
5. Completá el título y el contenido; la imagen destacada es opcional.
6. Elegí el estado **Publicado** para que el post aparezca en el listado público.
   Los borradores y los posts archivados no aparecen en el listado ni en la
   búsqueda.
7. Probá buscar una palabra del título o contenido y usá **Limpiar búsqueda**
   para volver al listado completo.
8. Editá o eliminá tus propias publicaciones.
9. Cerrá sesión y comprobá que las rutas de creación y edición requieren
   autenticación.
10. Si creaste un superusuario, ingresá en `/admin/` para revisar la
    administración.

## Imágenes, archivos estáticos y configuración local

- `MEDIA_URL` está configurado como `/media/` y `MEDIA_ROOT` apunta a la carpeta
  `media/` del proyecto.
- Durante el desarrollo, con `DEBUG=True`, Django sirve los archivos subidos
  desde `/media/`.
- Los templates comprueban si existe una imagen opcional antes de acceder a su
  URL y usan imágenes predeterminadas cuando corresponde.
- Los archivos estáticos generales están en `static/project/`; los específicos
  de las apps se mantienen dentro de sus carpetas `static/`.
- `.env.example` contiene solo valores de ejemplo. La clave real se configura
  localmente en `.env`, que no debe subirse al repositorio.
- `.gitignore` excluye `.venv/`, `__pycache__/`, `.env`, `db.sqlite3` y `media/`.
