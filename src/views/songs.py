from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from model import Artist, SetlistItem, Song
from storage import all_of, delete, find_by_id, save
from views.forms import FormError, optional, required
from views.permissions import ensure_admin

songs_bp = Blueprint("songs", __name__, url_prefix="/songs")


@songs_bp.route("/")
def list_songs():
    artists = {artist.id: artist for artist in all_of(Artist)}
    query = request.args.get("q", "").strip()
    songs = all_of(Song)
    if query:
        query_norm = query.casefold()
        songs = [
            song for song in songs
            if query_norm in song.title.casefold()
            or query_norm in song.album.casefold()
            or (
                artists.get(song.artist_id)
                and query_norm in artists[song.artist_id].name.casefold()
            )
        ]
    return render_template("songs/list.html", songs=songs, artists=artists, query=query)


@songs_bp.route("/new", methods=["GET", "POST"])
@login_required
def create_song():
    try:
        ensure_admin()
    except PermissionError as exc:
        flash(str(exc), "error")
        return redirect(url_for("songs.list_songs"))

    artists = all_of(Artist)
    if not artists:
        flash("Antes de crear canciones debes registrar al menos un artista.", "error")
        return redirect(url_for("artists.create_artist"))

    if request.method == "POST":
        try:
            artist_id = required(request.form, "artist_id", "artista")
            if find_by_id(Artist, artist_id) is None:
                raise FormError("El artista seleccionado no existe.")
            song = Song(
                required(request.form, "title", "título"),
                artist_id,
                optional(request.form, "duration"),
                optional(request.form, "album"),
                current_user.id,
            )
            save(song)
            flash("Canción creada correctamente.", "success")
            return redirect(url_for("songs.detail_song", song_id=song.id))
        except FormError as exc:
            flash(str(exc), "error")

    return render_template("songs/form.html", song=None, artists=artists)


@songs_bp.route("/<song_id>")
def detail_song(song_id):
    song = find_by_id(Song, song_id)
    if song is None:
        flash("La canción solicitada no existe.", "error")
        return redirect(url_for("songs.list_songs"))

    artist = find_by_id(Artist, song.artist_id)
    uses = [item for item in all_of(SetlistItem) if item.song_id == song.id]
    return render_template("songs/detail.html", song=song, artist=artist, uses=uses)


@songs_bp.route("/<song_id>/edit", methods=["GET", "POST"])
@login_required
def edit_song(song_id):
    song = find_by_id(Song, song_id)
    if song is None:
        flash("La canción solicitada no existe.", "error")
        return redirect(url_for("songs.list_songs"))
    try:
        ensure_admin()
    except PermissionError as exc:
        flash(str(exc), "error")
        return redirect(url_for("songs.detail_song", song_id=song.id))

    artists = all_of(Artist)
    if request.method == "POST":
        try:
            artist_id = required(request.form, "artist_id", "artista")
            if find_by_id(Artist, artist_id) is None:
                raise FormError("El artista seleccionado no existe.")
            song.title = required(request.form, "title", "título")
            song.artist_id = artist_id
            song.duration = optional(request.form, "duration")
            song.album = optional(request.form, "album")
            save(song)
            flash("Canción actualizada correctamente.", "success")
            return redirect(url_for("songs.detail_song", song_id=song.id))
        except FormError as exc:
            flash(str(exc), "error")
        except PermissionError as exc:
            flash(str(exc), "error")
            return redirect(url_for("songs.detail_song", song_id=song.id))

    return render_template("songs/form.html", song=song, artists=artists)


@songs_bp.route("/<song_id>/delete", methods=["POST"])
@login_required
def delete_song(song_id):
    song = find_by_id(Song, song_id)
    if song is None:
        flash("La canción ya no existe.", "error")
        return redirect(url_for("songs.list_songs"))

    try:
        ensure_admin()
    except PermissionError as exc:
        flash(str(exc), "error")
        return redirect(url_for("songs.detail_song", song_id=song.id))

    uses = [item for item in all_of(SetlistItem) if item.song_id == song.id]
    if uses:
        flash("No se puede borrar una canción que aparece en algún setlist.", "error")
        return redirect(url_for("songs.detail_song", song_id=song.id))

    delete(song)
    flash("Canción eliminada correctamente.", "success")
    return redirect(url_for("songs.list_songs"))
