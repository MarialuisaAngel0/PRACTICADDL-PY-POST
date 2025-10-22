````markdown
# Proyecto: Manipulación de estructuras de bases de datos PostgreSQL con Python y Docker

## 1. Introducción

El presente proyecto tiene como propósito demostrar el uso de operaciones DDL (Data Definition Language) a través de un script en **Python**, conectado a una base de datos **PostgreSQL** ejecutada en **Docker**.

Las operaciones DDL se utilizan para definir, modificar o eliminar estructuras dentro de una base de datos, como tablas y columnas.  
Mediante la librería **psycopg**, el script permite ejecutar estos comandos SQL de manera automatizada, facilitando la administración de la base de datos desde Python.

## 2. Tecnologías utilizadas

| Tecnología      | Descripción                                                                               |
| --------------- | ----------------------------------------------------------------------------------------- |
| **Docker**      | Permite crear y ejecutar contenedores para PostgreSQL y pgAdmin.                          |
| **PostgreSQL**  | Sistema gestor de bases de datos relacional utilizado en el proyecto.                     |
| **pgAdmin**     | Interfaz web para la gestión visual de PostgreSQL.                                        |
| **Python 3.13** | Lenguaje empleado para desarrollar el script de automatización.                           |
| **psycopg**     | Librería que permite la conexión y ejecución de consultas SQL en PostgreSQL desde Python. |

## 3. Arquitectura del entorno

El entorno está compuesto por dos contenedores Docker:

- **postgres_container:** contiene la base de datos PostgreSQL, disponible en el puerto `5433`.
- **pgadmin_container:** ofrece una interfaz gráfica para la administración de la base de datos, accesible desde el navegador en el puerto `5050`.

Ambos servicios se configuran y levantan mediante el archivo `docker-compose.yml`.

## 4. Configuración inicial

1. Iniciar los contenedores:

   ```bash
   docker compose up -d
````

2. Verificar que los contenedores estén en ejecución:

   ```bash
   docker ps
   ```

3. Acceder a pgAdmin a través del navegador:

   * URL: `http://localhost:5050`
   * Usuario y contraseña definidos en el archivo `docker-compose.yml`.

4. Comprobar la existencia de la base de datos `tarea_db`, la cual se crea de forma automática o mediante el script principal.

## 5. Script principal (`main.py`)

El archivo `main.py` contiene la lógica para realizar distintas operaciones DDL sobre la base de datos.
Entre las funciones principales se encuentran:

| Función               | Descripción                                                     |
| --------------------- | --------------------------------------------------------------- |
| `crear_tablas()`      | Crea las tablas `clientes` y `pedidos` si no existen.           |
| `agregar_columna()`   | Añade nuevas columnas a tablas existentes.                      |
| `renombrar_columna()` | Cambia el nombre de columnas (por ejemplo, `correo` → `email`). |
| `eliminar_columna()`  | Elimina columnas existentes.                                    |
| `agregar_check()`     | Agrega restricciones de validación a columnas.                  |
| `eliminar_tabla()`    | Elimina una tabla completa de la base de datos.                 |

Cada operación se ejecuta mediante sentencias SQL con el método `cur.execute()` de la librería **psycopg**.

## 6. Ejemplo de ejecución

Para ejecutar el script, se utiliza el siguiente comando:

```bash
python main.py
```

La salida en consola muestra las operaciones realizadas:

```
Base de datos ya existe: tarea_db

=== CREAR TABLAS ===
Tablas en public:
 - clientes
 - pedidos

Columnas de [clientes]:
  id              integer
  nombre          character varying
  email           character varying
  telefono        character varying
```

En caso de intentar modificar una columna inexistente, el script genera un error controlado:

```
psycopg.errors.UndefinedColumn: column "correo" does not exist
```

## 7. Consultas SQL complementarias

**Listar todas las tablas:**

```sql
SELECT table_name FROM information_schema.tables WHERE table_schema = 'public';
```

**Ver columnas de una tabla:**

```sql
SELECT column_name, data_type, is_nullable
FROM information_schema.columns
WHERE table_name = 'clientes';
```

**Eliminar una tabla manualmente:**

```sql
DROP TABLE IF EXISTS clientes;
```

## 8. Posibles errores y soluciones

| Error                                            | Causa                                         | Solución                                                        |
| ------------------------------------------------ | --------------------------------------------- | --------------------------------------------------------------- |
| `ModuleNotFoundError: No module named 'psycopg'` | La librería no está instalada.                | Instalar con `pip install psycopg[binary]`.                     |
| `psycopg.errors.UndefinedColumn`                 | Se intenta modificar una columna inexistente. | Verificar las columnas actuales antes de aplicar cambios.       |
| `Connection refused`                             | El contenedor de PostgreSQL no está activo.   | Revisar con `docker ps` y reiniciar con `docker compose up -d`. |

## 9. Limpieza del entorno

Para detener y eliminar los contenedores:

```bash
docker compose down
```

Para eliminar también los volúmenes y datos almacenados:

```bash
docker compose down -v
```

## 10. Conclusión

El proyecto permite observar cómo automatizar tareas de definición y modificación de estructuras de base de datos en PostgreSQL utilizando Python.
El uso de Docker facilita la replicación del entorno y evita configuraciones locales complejas, mientras que **psycopg** simplifica la ejecución de sentencias SQL desde código.
De esta forma, se logra un entorno controlado, reproducible y adaptable para prácticas o desarrollos de bases de datos.

