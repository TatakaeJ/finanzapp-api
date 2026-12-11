# Finanzapp-api
Finanzapp-api es una API REST donde cada usuario registra sus cuentas, categorías, ingresos y gastos, define presupuestos y consulta reportes (resumen mensual, gasto por categoría, balance) para llevar tus gastos principales con un mejor orden. En la versión actual contamos con la base del proyecto en Django implementando DRF con un CRUD funcional que usa la arquitectura REST y almacena los datos en PostgreSQL.

## Tecnologías 
- Python 3.15.2
- Django 6.1.3
- Django Rest Framework 3.18.3
- PostgreSQL 19.0

## Instalación
En esta sección se muestra el paso a paso de cómo se debe seguir para la correcta instalación del proyecto.
1. Clonar el proyecto
  - En la terminal que manejes (PowerShell, cmd, WSL) usamos el comando `git clone https://github.com/TatakaeJ/finanzapp-api.git`
2. Crear y activar el `.venv`
  - Para crear un entorno con Python usamos el comando `python -m venv .venv`
  - Para activar el entorno usaremos el comando o ruta `.venv\Scripts\activate` en Windows, si usas macOS o Linux el comando o ruta a usar es `source .venv/bin/activate`
3. Instalar `requirements.txt`
  - Para realizar la instalación de las dependencias necesarias para el proyecto que contiene el archivo `requirements.txt` se debe usar el comando `pip install -r requirements.txt`
4. Crear la base de datos en PostgreSQL
  - Para crear la base de datos primero necesitamos crear un usuario para asignar como propietario esta base de datos, esto lo hacemos con el comando:
        ```sql
        CREATE ROLE nombre_usuario 
        WITH LOGIN PASSWORD 'password';
        ```
- Creamos la base de datos y asignamos como propietario al usuario que se acaba de crear:
        ```sql
        CREATE DATABASE finanzapp_db 
        OWNER nombre_usuario;
        ```
- Le damos permiso al rol para que pueda crear bases de datos y darle autonomía sin necesidad de que sea un superusuario, con este comando el framework puede ejecutar sin restricciones test por medio de `python manage.py test`, y principalmente consultar, registrar, editar y eliminar registros en la base de datos:
        ```sql
        ALTER ROLE nombre_usuario CREATEDB;
        ```
- Por último se comprueba si el usuario se creó correctamente, la opción `rolcanlogin` debe salir en `true`:
        ```sql
        SELECT rolname, rolcanlogin 
        FROM pg_roles 
        WHERE rolname = 'nombre_usuario';
        ```
- Cada comando se ejecuta en pgAdmin
5. Copiar `.env.example` a `.env` y llenarlo
- En el repositorio se encuentra el archivo `.env.example`, este contiene las variables de entorno necesarias para el proyecto con valores de ejemplo, estas variables debes agregarlas a tu `.env` y editar sus valores con los valores reales de tu proyecto.
6. `migrate`
- Para tener la última versión de la base de datos debes usar el comando `python manage.py migrate` este comando ejecuta las migraciones para crear las tablas necesarias en PostgreSQL.
7. `runserver`
- Cuando ya tengas todas las configuraciones realizadas, usaremos el comando `python manage.py runserver` (todo esto estando dentro de tu venv activado) al ejecutarlo podrás correr el proyecto y comenzar a utilizarlo.

## Endpoints
En esta sección se encuentran los métodos funcionales de la API. La URL base es `http://127.0.0.1:8000`.
|Método|URL|Descripción|Código HTTP|
|------|---|-----------|-----------|
|GET|/api/categories/|Obtiene el listado de categorías creadas|200 OK|
|GET|/api/categories/id/|Obtiene la categoría por su `id` (no olvidar el slash final)|200 OK|
|POST|/api/categories/|Crea una categoría con `id`, `name`, `description` y `created_at`|201 Created|
|PUT|/api/categories/id/|Edita todo el registro, el dato `name` no puede estar vacío y debe enviarse obligatoriamente, es `required`, `description` al tener `blank=true` se puede enviar vacío no es `required`|200 OK|
|PATCH|/api/categories/id/|Edita el registro especificado en el parámetro `id`, puede editar un solo dato del registro|200 OK|
|DELETE|/api/categories/id/|Elimina el registro especificado en el parámetro `id`|204 No Content|

- Ejemplo de un GET:
    ```json
    {
        "id": 3,
        "name": "Salario",
        "description": "",
        "created_at": "2026-12-02T23:04:01.426706Z"
    }
    ```

## Pruebas
Si deseas probar cada uno de los métodos de la API por medio de alguna plataforma como Postman, en el repositorio en `docs/postman/FinanzAPI.postman_collection.json` encontrarás las pruebas necesarias, solo tendrás que importar la colección y tendrás cada prueba para cada método.