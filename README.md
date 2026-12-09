# Finanzapp-api
Finanzapp-api es una API REST donde cada usuario registra sus cuentas, categorías, ingresos y gastos, define presupuestos y consulta reportes (resumen mensual, gasto por categoría, balance) para llevar tus gastos principales con un mejor orden. En la versión actual contamos con la base del proyecto en DJango implementando DRF con un CRUD funcional que usa la arquitectura REST y almacena los datos en PostgreSQL.

## Tecnologías 
- python 3.15.2
- DJango 6.1.3
- DJango Rest Framework 3.18.3
- PostgreSQL 19.0

## Instalación
En esta sección se muestran el paso a paso de como se deben de seguir para la correcta instalación del proyecto.
1. Conar el proyecto
    - En la terminal que maneges (powershell, cmd, wsl) usamos el comando `git clone https://github.com/TatakaeJ/finanzapp-api.git`
2. Crear y activar el `.venv`
    - Para crear un entorno con python usamos el comando `python -m venv .venv`
    - Para activar el entorno usarmos el comando o ruta `.venv\Scripts\activate` en Windows, si usas macOS o Linux el comando o ruta a usar es `source .venv/bin/activate`
3. Instalar `requirements.txt`
    - Para realizar la instalación de las dependencias necesarias para el proyecto que contiene el archivo `requirements.txt` se debe de usar el comando `pip install -r requirements.txt`
4. Crear la base de datos en PostgreSQL
    - Para crear la base de datos primero necesitamos crear un usuario para asignar como propietario esta base de datos, esto o hacemos con el comando:
        ```sql
        CREATE ROLE nombre_usuario 
        WITH LOGIN PASSWORD 'password';
        ```
    - Creamos la base de datos y asignamos como propietario al usuario que se acaba de crear:
        ```sql
        CREATE DATABASE finanzapp_db 
        OWNER nombre_usuario;
        ```
    - Le damos permiso al rol para que pueda crear bases de datos y darle autonomia sin necesidad de que sea un super usuario, con este comando el framework puede ejecutar sin restricciones test por medio de `python manage.py test`, y principalmente consultar, registrar, editar y eliminar registros en la base de datos:
        ```sql
        ALTER ROLE nombre_usuario CREATEDB;
        ```
    - Por ultumo se comprueba si el usuario se creó correctamente, la opción `rolcanlogin` debe de salir en `true`:
        ```sql
        SELECT rolname, rolcanlogin 
        FROM pg_roles 
        WHERE rolname = 'nombre_usuario';
        ```
    - Cada comando se ejecuta en pgAdmin
5. Copiar `.env.example` a `.env` y llenarlo
    - En el repositorio se encuenta el archivo `.env.example`, este contiene llas variables de entorno necesarias para el proyecto con valores de ejemplo, estas variables debes de agregarlas a tu `.env` y editar sus valores con los valores reales de tu proyecto.
6. `migrate`
    - Para tener la ultima versión de la base de datos debes de usar el comando `python manage.py migrate` este comando ejecuta las migraciones para crear las tablas necesarias en PostgreSQL.
7. `runserver`
    - Cuando ya tengas todas las configuraciones realizadas, usaremos el comando `python manage.py runserver` (todo esto estando dentro de tu venv activado) al ejecutarlo podrás correr el proyecto y comenzar a utilizarlo.

## Endpoints
En esta sección se encuentran los metodos funcionales de la API. La url base es `http://127.0.0.1:8000`.
|Metodo|URL|Descrpción|Código HTTP|
|------|---|----------|-----------|
|GET|/api/categories/|Obtiene el listado de categorias creadas|200 OK|
|GET|/api/categories/id/|Obtiene la categoria por su `id` (no olvidar el slash final)|200 OK|
|POST|/api/categories/|Crea una categoria con `id`, `name`, `description` y `created_at`|201 Created|
|PUT|/api/categories/id/|Edita todo el registro, el dato `name` no puede estar vacío y debe de enviarce obligatoriamente, es `required`, `description` al tener `blanck=true` se puede enviar vacío no es `required`|200 OK|
|PATCH|/api/categories/id/|Edita el registro especificado en el parametro `id`, puede editar un solo dato del registro|200 OK|
|DELETE|/api/categories/id/|Elimina el registro especificado en el parametro `id`|204 No Content|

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
Si deseas probar cada uno de los metodos de la API por medio de alguna plataforma como Postman, en el repositorio en `docs/postman/FinanzAPI.postman_collection.json` encontraras las pruebas necesarias, solo tendras que importar la colección y tendras cada prueba para cada metodo.