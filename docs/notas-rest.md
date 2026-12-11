# Preguntas API REST
## ¿Qué es HTTP y cómo es una petición y una respuesta (partes principales)?
HTTP que en sus siglas en ingles significan Hypertext Transfer Protocol, es un protocolo de aplicación el cual se usa para realizar peticiones de datos, principalmente usado por la arquitectura cliente servidor en entornos web. Las peticiones son realizadas por el cliente al servidor con intermediarios como los proxys o las otras capas que acompañan a todo el proceso desde que se hace una petición hasta que se recive una respuesta, las peticiones se realizan por medio de los metodos GET, POST o PUT al servidor, principalmete de datos, y el servidor resiviendo esta peticiones realiza los diferentes procedimientos con el objetivo de proporcionar lo requerido.

## ¿Por qué REST es un estilo y no un protocolo? Menciona al menos tres principios, incluido sin estado.
Rest es un conjunto de principios y restricciones de diseño, es una guia sugerida más no es un estandar establecido obligatoriamente. Existen principalmente los siguientes principios:
- Cliente-servidor: Separa la interfaz, el estado almacenado del usuario y la lógica en los datos, esto peromite que cada una evolucione independientemente.
- Cacheable: Las respuestas indican si pueden guardar cache o no, esto hace que el rendimiendo de red se optimice y reduzca la latencia.
- Sistema de capas: Permite a los intermediarios como los proxys, sin que el usuario se de cuenta que se esta comunicamdo directamente con el servidor.
- Stateless: LAs peticiones que hace el cliente al servidor deben de tener toda la información necesaria, el servidor no guarda el conteto de la sesión.

## ¿Qué es un recurso, y cuáles serían los recursos de FinanzApp?
Los recursos son los que se consultan por medio de una URI para obtener información que el cliente pide por medio de esta URI, los recursos de FinanzApp serian por ejemplo: La información del usuario, las categorias, ingresos, gastos, consultas de reportes, vistas principales las cuales traen toda esa información.

## ¿Qué hace cada método (GET, POST, PUT, PATCH, DELETE) sobre un gasto?
Sobre un gasto esto metodos hacen lo siguiente: 
- GET: Obtener la información de los gastos que he tenido pidiendocelos al servidos.
- POST: Enviar información al servidor para almacenar los gastos que he tenido.
- PUT: Editar todo el gasto, como la cantidad y nombre del gasto y desde que cuenta estoy sacando ese gasto.
- PATCH: Tambien sirve para editar pero a diferencia de PUT, sirve para editar silamente un datos de todo lo que compete un gasto como solamente quiero editar el monto del gasto.
- DELETE: Es para eliminar el gasto.

## ¿Qué es JSON y por qué se usa tanto?
JSON en sus siglas en ingles significa JavaScript Object Notation, es un formato el cual se utiliza para manejar datos por ejemplo los datos personales de un usuiario, hoy en día se usa bastante por su facilidad de manipulación y de lectura.

## Request y response (petición y respuesta)
Estructura de una Request:
- Request line: metodo-URL-version
- Header lines: header field name: value
- Entity body: Cuerpo dependiendo el metodo ya que no es obligatorio para todos.
Estructura de una Response:
- Status line: version-status code-phrase 
- Header lines: header field name: value
- Entity body: Cuerpo que debuelve la petición, depende según el código de estado.

Ejemplo de una petición POST con código resultante 201 Created:
```json
{
    "id": 6,
    "name": "Entretenimiento",
    "description": "Gastos a la semana en salidas",
    "created_at": "2026-12-11T18:46:01.517610Z"
}
```
## Interfaz uniforme
Esto hace que cada parte del proyecto, tanto el cliente como el servidor usen la misma convención al realizar manipulaciones de recursos o algun procedimiento del recurso, y no tengan que inventar protocolos distintos en cada uno y haya una comunicación clara. De esta manera se evita por ejemplo rutas quemadas en el código cliente o tambien se evitan endpoints que no son claros ni practicos para manejar de las dos partes como /getOrder o /updateOrderStatus. Para los que consumen un api conviene la interfaz uniforme ya que pueden reutilizar sun conocimientos y herramientas para poder utilizar el API, de esta manera reduce la friccion técnica y hace que las integraciones sean mucho mas estables.

## Ejemplo JSON de un gasto
```json
{
    "id": 1,
    "name": "Video Juego",
    "amount": 76000,
    "description": "Estaba esperando que estuviera en descuento este juego, God of War",
    "created_at": "2026-12-02T23:03:54.070745Z",
    "category": "Entretenimiento",
    "source_account": "Gustos"
}
```
# Tarea para uno de los bloques de 25 min de los próximos días

Agrega a tus notas las partes de una petición y de una respuesta, y el principio de interfaz uniforme.
Escribe un ejemplo de un gasto en JSON, con los campos que tú elijas.
Para tres acciones sobre gastos (crear, editar solo el monto, borrar), escribe qué método y qué URL usarías, y qué código HTTP esperarías de respuesta.

# Códigos HTTP
## Familias de códigos HTTP
- 1XX - Código informativo
- 2XX - Todo salió correctamente
- 3XX - Redireccionamiento según sea el caso de la petición del cliente
- 4XX - El cliente se equivoco en la petición 
- 5XX - Error del lado del servidor

## Códigos que hay que dominar
- 200 OK: Cuando una petición salió bien (GET, PUT, PATCH).
- 201 Created: Es usado cuando se crea un nuevo recurso.
- 204 No Content: Se usa con PUT en casos que se guarda y se desea seguir editando un recurso, o un DELETE ya que no tiene que devolver un body.
- 400 Bad Request: Es usada cuando la peticion se realiza de manera erronea como errores de sintaxis.
- 401 Unauthorized: Se usa cuando faltan credenciales validas para acceser a algun recurso.
- 403 Forbidden: Se recibio la petición pero no se tiene el permiso para acceser a ese recurso.
- 404 Not Found: No se encuentra el recurso que se esta pidiando.
- 405 Method Not Allowed: Se recibio la solicitud pero el metodo a usar no esta permitido.
- 500 Internal Server Error: Error interno del servidor.

## Si alguien hace POST /api/categories/ sin el campo name, ¿qué código debería recibir?
Seria un código 400 ya que se está realizando la petición de manera equivocada.

## ¿Por qué un DELETE exitoso devuelve 204 y no 200?
Devuelve un 204 porque fue exitoso y ademas no devuelve un body consigo. Pero no hay un solo código correcto en DRF la convención es 204 (sin cuerpo) pero no quiere decir que usar 200 este mal.

## ¿Cuál es la diferencia entre 401 y 403?
403 es por falta de permisos y 401 es por no tener credenciales validas.

# Prueba de Postman
## PUT vs PATCH en DRF
PUT en DRF funciona basado en si es o no un dato requerido, si lo es lo va a necesitar pero si el dato por ejemplo blanck=True se puede dejar vacio y no será requerido por el PUT, y el PATCH funciona perfecto con o sin dato requerido.

## Errores 400 frente a 404
400 Bad Request se usa al momento de que un dato es requerido y no se está mandando en a petición y el error 404 es cuando no encuentra el registro que se pidió en la petición.

## Idempotencia
GET, PUT y DELETE son idempotentes ya que a la primera vez que se realiza las siguientes peticiones van a dar el mismo resultado pero POST no es idempotente, siempre que se realiza crea un nuevo registro, en algún momento por alguna razón de que se caiga el servidor por un momento, puede generar dublicados.

## La barra final en las URLs
En la estructura de DRF la barra o slash final es requerida, sin esta barra al momento de realizar un PUT o PATCH se puede perder el body, pero DJango sabe que esto puede destruir los datos entonces lanza un RunTimeError.

# Comando GIT
## Dejar de seguir un archivo sin quitarlo del local
- git rm --cached "archivo"