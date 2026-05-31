# SetList — Especificación inicial

## Objetivo

SetList es una aplicación web para registrar conciertos y construir un archivo colaborativo de setlists
aportadas por usuarios. El diseño se ajusta a los requisitos del proyecto ALS: Flask, Jinja2, Flask-Login,
Sirope/Redis, formularios, almacenamiento persistente, CRUD y navegación entre entidades relacionadas.

## Tecnologías

| Componente     | Tecnología                         |
|----------------|------------------------------------|
| Backend        | Flask (Python)                     |
| Plantillas     | Jinja2                             |
| Autenticación  | Flask-Login                        |
| Almacenamiento | Sirope sobre Redis                 |
| Front-end      | Pico CSS v2 + estilos propios      |

## Entidades

SetList almacena **siete entidades evaluables** además del usuario de autenticación:

| Entidad       | Descripción                                                      |
|---------------|------------------------------------------------------------------|
| `Artist`      | Artista o grupo musical. Origen de canciones y conciertos.       |
| `Venue`       | Recinto donde se celebra un concierto.                           |
| `Concert`     | Concierto asociado a un artista y a un recinto.                  |
| `Song`        | Canción asociada a un artista.                                   |
| `UserSetlist` | Setlist creada por un usuario para un concierto concreto.        |
| `SetlistItem` | Entrada ordenada que relaciona una setlist con una canción.      |
| `SetlistLike` | Like de un usuario a una setlist.                                |

`User` no se contabiliza como entidad evaluable según el enunciado.

## Reglas de integridad estructural

- Borrar un artista elimina sus canciones, conciertos, setlists, entradas y likes asociados.
- Borrar un concierto elimina sus setlists, entradas y likes.
- Borrar un recinto con conciertos asociados se bloquea para evitar conciertos sin recinto.
- Borrar una canción usada en setlists se bloquea para evitar setlists incompletas.
- Un usuario solo puede modificar o eliminar las setlists que ha creado.
- Un usuario solo puede dar un like una vez a la misma setlist; puede retirarlo pulsando el corazón de nuevo.
- Si una referencia no se puede recuperar, la interfaz informa al usuario y evita romper la navegación.

## Funcionalidades principales

- Registro, login y logout de usuarios.
- CRUD de artistas, recintos, canciones y conciertos reservado a administradores.
- Creación de setlists por usuarios autenticados.
- Gestión de canciones dentro de la setlist propia (añadir, ordenar, eliminar).
- Likes en setlists; ordenación por número de likes.
- Páginas personales con setlists creadas y setlists que gustan al usuario.
- Navegación entre objetos relacionados: artista → canciones/conciertos, concierto → setlists, etc.
- Mensajes de error esperados mediante `flash`.
- Páginas de error 404, 500 y 503 (Redis no disponible).

## Criterios del enunciado cubiertos

| Criterio           | Cobertura en SetList                                                    |
|--------------------|-------------------------------------------------------------------------|
| Correcto           | CRUD completo y relaciones navegables en las dos direcciones.           |
| Robusto            | Validaciones, comprobaciones de existencia y errores controlados.       |
| Amigable           | Menú global, botones de vuelta, corazones de like y estados vacíos.     |
| Organizado         | Módulo por entidad en `model/`; blueprints por área funcional.          |
| Integridad         | Borrado en cascada o bloqueado; plantillas tolerantes a refs. ausentes. |
| Complejidad máxima | 7 entidades evaluables — franja de nota máxima según el enunciado.      |
