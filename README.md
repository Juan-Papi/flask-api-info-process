# API de Procesamiento de CVs con Flask

Esta es una API REST construida con Flask diseñada para recibir archivos de Curriculum Vitae (CV) en formato PDF, extraer su contenido y devolver la información de manera estructurada en formato JSON.

## Características ✨

* **Endpoints RESTful** para la gestión y procesamiento de archivos.
* **Extracción de texto** de archivos PDF.
* Conexión con base de datos **MySQL** para futuras funcionalidades.
* Estructura de proyecto **escalable** basada en Blueprints y Application Factory.

## Prerrequisitos 📋

* **Python 3.8+**
* **MySQL Server** (o un equivalente como MariaDB).
* Un gestor de paquetes de Python como **pip**.

## Instalación y Configuración ⚙️

Sigue estos pasos para configurar el entorno de desarrollo local.

1.  **Clona el repositorio (si aplica):**
    ```bash
    git clone <URL-de-tu-repositorio>
    cd flask-api
    ```

2.  **Crea y activa el entorno virtual:**
    * Este comando crea una carpeta `venv` que aislará las dependencias del proyecto.
    ```bash
    python -m venv venv
    ```
    * Activa el entorno (el comando varía según tu sistema operativo):
    ```bash
    # En Windows (PowerShell/CMD)
    .\venv\Scripts\Activate

    # En macOS / Linux
    source venv/bin/activate
    ```

3.  **Instala las dependencias:**
    * El archivo `requirements.txt` contiene todas las librerías necesarias para el proyecto.
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configura la base de datos:**
    * Asegúrate de que tu servidor MySQL esté en ejecución.
    * Crea una base de datos llamada `OptiHire`.
    * Verifica que la configuración de conexión en `src/__init__.py` coincida con tus credenciales de MySQL (host, usuario, contraseña).

## Flujo de Trabajo (Development Workflow) 🚀

1.  **Inicia tu sesión de trabajo:** Activa siempre el entorno virtual antes de empezar.
    ```bash
    .\venv\Scripts\Activate
    ```
2.  **Ejecuta la aplicación:** Inicia el servidor de desarrollo para probar tus cambios.
    ```bash
    python run.py
    ```
    La API estará disponible en `http://127.0.0.1:5000`.

3.  **Finaliza tu sesión de trabajo:** Cuando termines de programar, puedes desactivar el entorno virtual. Esto devuelve tu terminal a su estado normal.
    ```bash
    deactivate
    ```

## Manejo de Dependencias 📦

El archivo `requirements.txt` es fundamental para mantener un registro de las librerías que utiliza el proyecto.

### ¿Cuándo y cómo actualizar `requirements.txt`?

Debes actualizar este archivo **cada vez que instales una nueva librería** en tu entorno virtual. Por ejemplo, si instalas una librería para análisis de datos:

```bash
pip install pandas
```

Para guardar la lista actualizada de todas las librerías y sus versiones exactas en `requirements.txt`, ejecuta el siguiente comando (esto sobrescribirá el archivo con la lista actual):

```bash
pip freeze > requirements.txt
```

Así, te aseguras de que cualquier persona que clone el proyecto pueda instalar exactamente las mismas dependencias.

## Ejemplo de Procesamiento de CVs 📄

### Endpoint Principal

**POST** `/api/v1/parse-cv`

Este endpoint recibe un archivo PDF de Curriculum Vitae mediante una solicitud `multipart/form-data` y procesa su contenido para extraer información relevante.

#### Solicitud

- Tipo: `multipart/form-data`
- Clave: `file` (contiene el archivo PDF)

#### Ejemplo de uso con `curl`:

```bash
curl -X POST http://127.0.0.1:5000/api/v1/parse-cv \
    -F "file=@/ruta/al/cv.pdf"
```

#### Respuesta Exitosa (`200 OK`)

```json
{
        "message": "Archivo recibido correctamente",
        "filename": "nombre_del_cv.pdf",
        "data": {
                "nombre": "John Doe",
                "email": "john.doe@example.com",
                "telefono": "+123456789",
                "habilidades": ["Python", "Flask", "SQL"]
        }
}
```

Este ejemplo muestra cómo la API extrae y estructura la información principal del CV enviado.
