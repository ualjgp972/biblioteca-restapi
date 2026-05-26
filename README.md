# API REST - Gestión de Biblioteca

## Descripción
Esta API REST ha sido desarrollada con **FastAPI** y **MySQL** para gestionar de forma eficiente el catálogo y los préstamos de una biblioteca. La arquitectura funciona sobre contenedores Docker, proporcionando un entorno aislado con un servidor Uvicorn para la API y una base de datos MySQL 8.0 con persistencia de datos.

La API permite realizar operaciones CRUD sobre los libros (crear, leer, actualizar y eliminar) y gestionar la lógica de préstamos y devoluciones de ejemplares conectándose a procedimientos almacenados directamente en la base de datos (`RealizarPrestamo` y `DevolverLibro`).

---

## Documentación de Endpoints

### 1. Listar todos los libros
- **Método y Ruta:** `GET /books/`
- **Descripción:** Obtiene una lista completa de todos los libros disponibles en el catálogo de la biblioteca.
- **Ejemplo de Respuesta (200 OK):**
```json
  [
    {
      "titulo": "El Señor de los Anillos",
      "autor": "J.R.R. Tolkien",
      "editorial": "Minotauro",
      "publicadoEn": 1954,
      "categoria": "Fantasía",
      "id": 1
    }
  ]

Obtener un libro específico
  GET /books/{book_id}

  Obtiene la información detallada de un libro concreto indicando su ID en la URL.

  {
    "titulo": "El Señor de los Anillos",
    "autor": "J.R.R. Tolkien",
    "editorial": "Minotauro",
    "publicadoEn": 1954,
    "categoria": "Fantasía",
    "id": 1
  }

Crear un nuevo libro
  POST /books/

  Registra un nuevo libro en la base de datos de la biblioteca.

  {
    "titulo": "Dune",
    "autor": "Frank Herbert",
    "editorial": "Chilton Books",
    "publicadoEn": 1965,
    "categoria": "Ciencia Ficción"
  }

  Ejemplo de Respuesta (201 Created)

  {
    "titulo": "Dune",
    "autor": "Frank Herbert",
    "editorial": "Chilton Books",
    "publicadoEn": 1965,
    "categoria": "Ciencia Ficción",
    "id": 15
  }

Actualizar un libro
    PUT /books/{book_id}

    Actualiza los datos de un libro existente identificándolo por su ID.

    {
    "titulo": "Dune (Edición Revisada)",
    "autor": "Frank Herbert",
    "editorial": "Nueva Editorial",
    "publicadoEn": 1965,
    "categoria": "Ciencia Ficción"
  }

  Ejemplo de Respuesta (200 OK):

  {
    "titulo": "Dune (Edición Revisada)",
    "autor": "Frank Herbert",
    "editorial": "Nueva Editorial",
    "publicadoEn": 1965,
    "categoria": "Ciencia Ficción",
    "id": 15
  }

Eliminar un libro
    DELETE /books/{book_id}

    Elimina un libro del sistema. Si el libro tiene ejemplares o reseñas asociadas, la API devolverá un error HTTP 409 (Conflicto) por restricciones de clave foránea.

    Ejemplo de Respuesta (204 No Content):
    (La petición se realiza con éxito pero no devuelve ningún cuerpo JSON)  

Registrar un préstamo
    POST /loans/

    Ejecuta el procedimiento almacenado RealizarPrestamo en MySQL para asignar el préstamo de un ejemplar a un usuario. Verifica si el usuario tiene sanciones o si el ejemplar está disponible.

    {
    "numeroInventario": "INV001",
    "idUsuario": 1
    }

    Ejemplo de Respuesta (200 OK):

    {
    "message": "Préstamo registrado con éxito"
  }

Devolver un ejemplar prestado
    POST /loans/return

    Ejecuta el procedimiento almacenado DevolverLibro en MySQL para registrar la devolución de un ejemplar. Automáticamente marca el libro como 'Disponible' y calcula las sanciones en caso de retraso.

    {
    "numeroInventario": "INV001",
    "idUsuario": 1
   }

   Ejemplo de Respuesta (200 OK):

   {
    "message": "Devolución registrada con éxito"
   }