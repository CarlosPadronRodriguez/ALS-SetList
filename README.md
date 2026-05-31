# SetList

Aplicación web para gestionar artistas, conciertos y setlists aportadas por usuarios.

## Ejecución local

Desde la carpeta `src/`:

```bash
pip install -r requirements.txt
redis-server &
flask --app app run
```

También funciona con la variable habitual:

```bash
set FLASK_APP=app
flask run
```

## Redis en Windows

Redis escucha por defecto en `127.0.0.1:6379`, que es lo que usa Sirope. En Windows, la opción recomendada para desarrollo es instalar Memurai Developer Edition, compatible con Redis.

Pasos:

1. Descargar Memurai Developer Edition desde `https://www.memurai.com/get-memurai`.
2. Instalarlo como servicio de Windows y mantener el puerto `6379`.
3. Comprobar la conexión:

```powershell
memurai-cli ping
```

La respuesta esperada es `PONG`.

Si se usa Linux o WSL con Ubuntu basta con:

```bash
redis-server &
```

## Datos de ejemplo

Con Redis arrancado, desde `src/`:

```bash
python scripts/seed_data.py
```

El script crea usuarios, artistas, recintos, canciones, conciertos, setlists y likes de ejemplo. El primer usuario registrado obtiene el rol de administrador.

## Entidades principales

- `Artist`: artistas o bandas.
- `Venue`: recintos.
- `Concert`: concierto de un artista en un recinto.
- `Song`: canción de un artista.
- `UserSetlist`: setlist creada por un usuario para un concierto.
- `SetlistItem`: posición de una canción dentro de una setlist.
- `SetlistLike`: like de un usuario a una setlist.

Los usuarios se gestionan con Flask-Login y no se contabilizan como entidad evaluable.

## Documentación

La memoria técnica completa está en `doc/documentacion.pdf`.
