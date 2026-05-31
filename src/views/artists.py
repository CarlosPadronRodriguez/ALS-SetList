from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from model import Artist, Concert, SetlistItem, SetlistLike, Song, UserSetlist
from storage import all_of, delete, find_by_id, save
from views.forms import FormError, optional, required
from views.permissions import ensure_admin

artists_bp = Blueprint("artists", __name__, url_prefix="/artists")


@artists_bp.route("/")
def list_artists():
    query = request.args.get("q", "").strip()
    artists = all_of(Artist)
    if query:
        query_norm = query.casefold()
        artists = [
            artist for artist in artists
            if query_norm in artist.name.casefold()
            or query_norm in artist.genre.casefold()
            or query_norm in artist.country.casefold()
        ]
    return render_template("artists/list.html", artists=artists, query=query)


@artists_bp.route("/new", methods=["GET", "POST"])
@login_required
def create_artist():
    try:
        ensure_admin()
    except PermissionError as exc:
        flash(str(exc), "error")
        return redirect(url_for("artists.list_artists"))

    if request.method == "POST":
        try:
            artist = Artist(
                required(request.form, "name", "nombre"),
                optional(request.form, "country"),
                optional(request.form, "genre"),
                optional(request.form, "description"),
                current_user.id,
            )
            save(artist)
            flash("Artista creado correctamente.", "success")
            return redirect(url_for("artists.detail_artist", artist_id=artist.id))
        except FormError as exc:
            flash(str(exc), "error")

    return render_template("artists/form.html", artist=None)


@artists_bp.route("/<artist_id>")
def detail_artist(artist_id):
    artist = find_by_id(Artist, artist_id)
    if artist is None:
        flash("El artista solicitado no existe.", "error")
        return redirect(url_for("artists.list_artists"))

    concerts = [concert for concert in all_of(Concert) if concert.artist_id == artist.id]
    songs = [song for song in all_of(Song) if song.artist_id == artist.id]
    return render_template("artists/detail.html", artist=artist, concerts=concerts, songs=songs)


@artists_bp.route("/<artist_id>/edit", methods=["GET", "POST"])
@login_required
def edit_artist(artist_id):
    artist = find_by_id(Artist, artist_id)
    if artist is None:
        flash("El artista solicitado no existe.", "error")
        return redirect(url_for("artists.list_artists"))
    try:
        ensure_admin()
    except PermissionError as exc:
        flash(str(exc), "error")
        return redirect(url_for("artists.detail_artist", artist_id=artist.id))

    if request.method == "POST":
        try:
            artist.name = required(request.form, "name", "nombre")
            artist.country = optional(request.form, "country")
            artist.genre = optional(request.form, "genre")
            artist.description = optional(request.form, "description")
            save(artist)
            flash("Artista actualizado correctamente.", "success")
            return redirect(url_for("artists.detail_artist", artist_id=artist.id))
        except FormError as exc:
            flash(str(exc), "error")
        except PermissionError as exc:
            flash(str(exc), "error")
            return redirect(url_for("artists.detail_artist", artist_id=artist.id))

    return render_template("artists/form.html", artist=artist)


@artists_bp.route("/<artist_id>/delete", methods=["POST"])
@login_required
def delete_artist(artist_id):
    artist = find_by_id(Artist, artist_id)
    if artist is None:
        flash("El artista ya no existe.", "error")
        return redirect(url_for("artists.list_artists"))

    try:
        ensure_admin()
    except PermissionError as exc:
        flash(str(exc), "error")
        return redirect(url_for("artists.detail_artist", artist_id=artist.id))

    concerts = [concert for concert in all_of(Concert) if concert.artist_id == artist.id]
    songs = [song for song in all_of(Song) if song.artist_id == artist.id]
    concert_ids = {concert.id for concert in concerts}
    song_ids = {song.id for song in songs}

    user_setlist_ids = {user_setlist.id for user_setlist in all_of(UserSetlist) if user_setlist.concert_id in concert_ids}
    for like in all_of(SetlistLike):
        if like.user_setlist_id in user_setlist_ids:
            delete(like)
    for item in all_of(SetlistItem):
        if getattr(item, "user_setlist_id", None) in user_setlist_ids or item.song_id in song_ids:
            delete(item)
    for user_setlist in all_of(UserSetlist):
        if user_setlist.concert_id in concert_ids:
            delete(user_setlist)
    for concert in concerts:
        delete(concert)
    for song in songs:
        delete(song)
    delete(artist)

    flash("Artista eliminado junto con sus conciertos, canciones, setlists y likes.", "success")
    return redirect(url_for("artists.list_artists"))
