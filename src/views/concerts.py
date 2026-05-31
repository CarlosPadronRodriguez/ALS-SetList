from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from model import Artist, Concert, SetlistItem, SetlistLike, Song, User, UserSetlist, Venue
from storage import all_of, delete, find_by_id, find_first, save
from views.forms import FormError, optional, required, required_date, required_int
from views.permissions import ensure_admin, ensure_owner

concerts_bp = Blueprint("concerts", __name__, url_prefix="/concerts")


def _concert_context(concert):
    artist = find_by_id(Artist, concert.artist_id)
    venue = find_by_id(Venue, concert.venue_id)
    user_setlists = [item for item in all_of(UserSetlist) if item.concert_id == concert.id]
    songs = {song.id: song for song in all_of(Song)}
    users = {user.id: user for user in all_of(User)}
    likes = all_of(SetlistLike)
    items_by_setlist = {}
    likes_by_setlist = {}
    liked_by_current_user = {}
    for user_setlist in user_setlists:
        items_by_setlist[user_setlist.id] = sorted(
            [item for item in all_of(SetlistItem) if getattr(item, "user_setlist_id", None) == user_setlist.id],
            key=lambda item: item.position,
        )
        setlist_likes = [like for like in likes if like.user_setlist_id == user_setlist.id]
        likes_by_setlist[user_setlist.id] = len(setlist_likes)
        liked_by_current_user[user_setlist.id] = (
            current_user.is_authenticated
            and any(like.user_id == current_user.id for like in setlist_likes)
        )
    user_setlists = sorted(
        user_setlists,
        key=lambda item: (likes_by_setlist.get(item.id, 0), len(items_by_setlist.get(item.id, [])), item.created_at),
        reverse=True,
    )
    return artist, venue, user_setlists, songs, users, items_by_setlist, likes_by_setlist, liked_by_current_user


@concerts_bp.route("/")
def list_concerts():
    artists = {artist.id: artist for artist in all_of(Artist)}
    venues = {venue.id: venue for venue in all_of(Venue)}
    concerts = sorted(all_of(Concert), key=lambda concert: concert.concert_date, reverse=True)
    query = request.args.get("q", "").strip()
    date_from = request.args.get("date_from", "").strip()
    date_to = request.args.get("date_to", "").strip()

    if query:
        query_norm = query.casefold()
        concerts = [
            concert for concert in concerts
            if query_norm in concert.title.casefold()
            or (
                artists.get(concert.artist_id)
                and query_norm in artists[concert.artist_id].name.casefold()
            )
            or (
                venues.get(concert.venue_id)
                and query_norm in venues[concert.venue_id].name.casefold()
            )
        ]

    if date_from:
        try:
            from_date = required_date(request.args, "date_from", "fecha desde")
            concerts = [concert for concert in concerts if concert.concert_date >= from_date]
        except FormError as exc:
            flash(str(exc), "error")

    if date_to:
        try:
            to_date = required_date(request.args, "date_to", "fecha hasta")
            concerts = [concert for concert in concerts if concert.concert_date <= to_date]
        except FormError as exc:
            flash(str(exc), "error")

    return render_template(
        "concerts/list.html",
        concerts=concerts,
        artists=artists,
        venues=venues,
        query=query,
        date_from=date_from,
        date_to=date_to,
    )


@concerts_bp.route("/new", methods=["GET", "POST"])
@login_required
def create_concert():
    try:
        ensure_admin()
    except PermissionError as exc:
        flash(str(exc), "error")
        return redirect(url_for("concerts.list_concerts"))

    artists = all_of(Artist)
    venues = all_of(Venue)
    if not artists:
        flash("Antes de crear conciertos debes registrar al menos un artista.", "error")
        return redirect(url_for("artists.create_artist"))
    if not venues:
        flash("Antes de crear conciertos debes registrar al menos un recinto.", "error")
        return redirect(url_for("venues.create_venue"))

    if request.method == "POST":
        try:
            artist_id = required(request.form, "artist_id", "artista")
            venue_id = required(request.form, "venue_id", "recinto")
            if find_by_id(Artist, artist_id) is None:
                raise FormError("El artista seleccionado no existe.")
            if find_by_id(Venue, venue_id) is None:
                raise FormError("El recinto seleccionado no existe.")

            concert = Concert(
                required(request.form, "title", "título"),
                artist_id,
                venue_id,
                required_date(request.form, "concert_date", "fecha"),
                optional(request.form, "tour"),
                optional(request.form, "notes"),
                current_user.id,
            )
            save(concert)
            flash("Concierto creado correctamente.", "success")
            return redirect(url_for("concerts.detail_concert", concert_id=concert.id))
        except FormError as exc:
            flash(str(exc), "error")

    return render_template("concerts/form.html", concert=None, artists=artists, venues=venues)


@concerts_bp.route("/<concert_id>")
def detail_concert(concert_id):
    concert = find_by_id(Concert, concert_id)
    if concert is None:
        flash("El concierto solicitado no existe.", "error")
        return redirect(url_for("concerts.list_concerts"))

    (
        artist,
        venue,
        user_setlists,
        songs,
        users,
        items_by_setlist,
        likes_by_setlist,
        liked_by_current_user,
    ) = _concert_context(concert)
    if artist is None or venue is None:
        flash("El concierto tiene referencias incompletas y no puede mostrarse con normalidad.", "error")

    return render_template(
        "concerts/detail.html",
        concert=concert,
        artist=artist,
        venue=venue,
        user_setlists=user_setlists,
        songs=songs,
        users=users,
        items_by_setlist=items_by_setlist,
        likes_by_setlist=likes_by_setlist,
        liked_by_current_user=liked_by_current_user,
    )


@concerts_bp.route("/<concert_id>/edit", methods=["GET", "POST"])
@login_required
def edit_concert(concert_id):
    concert = find_by_id(Concert, concert_id)
    if concert is None:
        flash("El concierto solicitado no existe.", "error")
        return redirect(url_for("concerts.list_concerts"))
    try:
        ensure_admin()
    except PermissionError as exc:
        flash(str(exc), "error")
        return redirect(url_for("concerts.detail_concert", concert_id=concert.id))

    artists = all_of(Artist)
    venues = all_of(Venue)
    if request.method == "POST":
        try:
            artist_id = required(request.form, "artist_id", "artista")
            venue_id = required(request.form, "venue_id", "recinto")
            if find_by_id(Artist, artist_id) is None:
                raise FormError("El artista seleccionado no existe.")
            if find_by_id(Venue, venue_id) is None:
                raise FormError("El recinto seleccionado no existe.")

            concert.title = required(request.form, "title", "título")
            concert.artist_id = artist_id
            concert.venue_id = venue_id
            concert.concert_date = required_date(request.form, "concert_date", "fecha")
            concert.tour = optional(request.form, "tour")
            concert.notes = optional(request.form, "notes")
            save(concert)
            flash("Concierto actualizado correctamente.", "success")
            return redirect(url_for("concerts.detail_concert", concert_id=concert.id))
        except FormError as exc:
            flash(str(exc), "error")
        except PermissionError as exc:
            flash(str(exc), "error")
            return redirect(url_for("concerts.detail_concert", concert_id=concert.id))

    return render_template("concerts/form.html", concert=concert, artists=artists, venues=venues)


@concerts_bp.route("/<concert_id>/delete", methods=["POST"])
@login_required
def delete_concert(concert_id):
    concert = find_by_id(Concert, concert_id)
    if concert is None:
        flash("El concierto ya no existe.", "error")
        return redirect(url_for("concerts.list_concerts"))

    try:
        ensure_admin()
    except PermissionError as exc:
        flash(str(exc), "error")
        return redirect(url_for("concerts.detail_concert", concert_id=concert.id))

    setlist_ids = {user_setlist.id for user_setlist in all_of(UserSetlist) if user_setlist.concert_id == concert.id}
    for like in all_of(SetlistLike):
        if like.user_setlist_id in setlist_ids:
            delete(like)
    for item in all_of(SetlistItem):
        if getattr(item, "user_setlist_id", None) in setlist_ids:
            delete(item)
    for user_setlist in all_of(UserSetlist):
        if user_setlist.concert_id == concert.id:
            delete(user_setlist)
    delete(concert)

    flash("Concierto eliminado junto con sus setlists y likes.", "success")
    return redirect(url_for("concerts.list_concerts"))


@concerts_bp.route("/<concert_id>/setlists/new", methods=["POST"])
@login_required
def create_user_setlist(concert_id):
    concert = find_by_id(Concert, concert_id)
    if concert is None:
        flash("El concierto solicitado no existe.", "error")
        return redirect(url_for("concerts.list_concerts"))

    try:
        user_setlist = UserSetlist(
            concert.id,
            current_user.id,
            required(request.form, "title", "título"),
            optional(request.form, "notes"),
        )
        save(user_setlist)
        flash("Setlist creada correctamente.", "success")
        return redirect(url_for("concerts.detail_user_setlist", concert_id=concert.id, setlist_id=user_setlist.id))
    except FormError as exc:
        flash(str(exc), "error")

    return redirect(url_for("concerts.detail_concert", concert_id=concert.id))


@concerts_bp.route("/<concert_id>/setlists/<setlist_id>")
def detail_user_setlist(concert_id, setlist_id):
    concert = find_by_id(Concert, concert_id)
    user_setlist = find_by_id(UserSetlist, setlist_id)
    if concert is None:
        flash("El concierto solicitado no existe.", "error")
        return redirect(url_for("concerts.list_concerts"))
    if user_setlist is None or user_setlist.concert_id != concert.id:
        flash("La setlist solicitada no existe.", "error")
        return redirect(url_for("concerts.detail_concert", concert_id=concert.id))

    artist = find_by_id(Artist, concert.artist_id)
    venue = find_by_id(Venue, concert.venue_id)
    songs = {song.id: song for song in all_of(Song)}
    available_songs = [song for song in all_of(Song) if song.artist_id == concert.artist_id]
    items = sorted(
        [item for item in all_of(SetlistItem) if getattr(item, "user_setlist_id", None) == user_setlist.id],
        key=lambda item: item.position,
    )
    users = {user.id: user for user in all_of(User)}
    likes = [like for like in all_of(SetlistLike) if like.user_setlist_id == user_setlist.id]
    liked_by_current_user = False
    if current_user.is_authenticated:
        liked_by_current_user = any(
            like.user_id == current_user.id for like in likes
        )

    return render_template(
        "concerts/setlist_detail.html",
        concert=concert,
        artist=artist,
        venue=venue,
        user_setlist=user_setlist,
        items=items,
        songs=songs,
        available_songs=available_songs,
        users=users,
        likes_count=len(likes),
        liked_by_current_user=liked_by_current_user,
    )


@concerts_bp.route("/<concert_id>/setlists/<setlist_id>/delete", methods=["POST"])
@login_required
def delete_user_setlist(concert_id, setlist_id):
    concert = find_by_id(Concert, concert_id)
    user_setlist = find_by_id(UserSetlist, setlist_id)
    if concert is None:
        flash("El concierto solicitado no existe.", "error")
        return redirect(url_for("concerts.list_concerts"))
    if user_setlist is None or user_setlist.concert_id != concert.id:
        flash("La setlist ya no existe.", "error")
        return redirect(url_for("concerts.detail_concert", concert_id=concert.id))

    try:
        ensure_owner(user_setlist, "Solo puedes eliminar setlists creadas por ti.")
    except PermissionError as exc:
        flash(str(exc), "error")
        return redirect(url_for("concerts.detail_user_setlist", concert_id=concert.id, setlist_id=user_setlist.id))

    for like in all_of(SetlistLike):
        if like.user_setlist_id == user_setlist.id:
            delete(like)
    for item in all_of(SetlistItem):
        if getattr(item, "user_setlist_id", None) == user_setlist.id:
            delete(item)
    delete(user_setlist)
    flash("Setlist eliminada correctamente.", "success")
    return redirect(url_for("concerts.detail_concert", concert_id=concert.id))


@concerts_bp.route("/<concert_id>/setlists/<setlist_id>/items/add", methods=["POST"])
@login_required
def add_setlist_item(concert_id, setlist_id):
    concert = find_by_id(Concert, concert_id)
    user_setlist = find_by_id(UserSetlist, setlist_id)
    if concert is None:
        flash("El concierto solicitado no existe.", "error")
        return redirect(url_for("concerts.list_concerts"))
    if user_setlist is None or user_setlist.concert_id != concert.id:
        flash("La setlist solicitada no existe.", "error")
        return redirect(url_for("concerts.detail_concert", concert_id=concert.id))

    try:
        ensure_owner(user_setlist, "Solo puedes modificar setlists creadas por ti.")
        song_id = required(request.form, "song_id", "canción")
        song = find_by_id(Song, song_id)
        if song is None or song.artist_id != concert.artist_id:
            raise FormError("La canción debe existir y pertenecer al artista del concierto.")
        item = SetlistItem(
            user_setlist.id,
            song.id,
            required_int(request.form, "position", "orden", min_value=1),
            optional(request.form, "section") or "Principal",
            optional(request.form, "notes"),
        )
        save(item)
        flash("Canción añadida a la setlist.", "success")
    except (FormError, PermissionError) as exc:
        flash(str(exc), "error")

    return redirect(url_for("concerts.detail_user_setlist", concert_id=concert.id, setlist_id=user_setlist.id))


@concerts_bp.route("/<concert_id>/setlists/<setlist_id>/items/<item_id>/delete", methods=["POST"])
@login_required
def delete_setlist_item(concert_id, setlist_id, item_id):
    concert = find_by_id(Concert, concert_id)
    user_setlist = find_by_id(UserSetlist, setlist_id)
    item = find_by_id(SetlistItem, item_id)
    if concert is None:
        flash("El concierto solicitado no existe.", "error")
        return redirect(url_for("concerts.list_concerts"))
    if user_setlist is None or user_setlist.concert_id != concert.id:
        flash("La setlist solicitada no existe.", "error")
        return redirect(url_for("concerts.detail_concert", concert_id=concert.id))
    if item is None or getattr(item, "user_setlist_id", None) != user_setlist.id:
        flash("La entrada de la setlist ya no existe.", "error")
        return redirect(url_for("concerts.detail_user_setlist", concert_id=concert.id, setlist_id=user_setlist.id))

    try:
        ensure_owner(user_setlist, "Solo puedes modificar setlists creadas por ti.")
    except PermissionError as exc:
        flash(str(exc), "error")
        return redirect(url_for("concerts.detail_user_setlist", concert_id=concert.id, setlist_id=user_setlist.id))

    delete(item)
    flash("Canción retirada de la setlist.", "success")
    return redirect(url_for("concerts.detail_user_setlist", concert_id=concert.id, setlist_id=user_setlist.id))


@concerts_bp.route("/<concert_id>/setlists/<setlist_id>/like", methods=["POST"])
@login_required
def toggle_setlist_like(concert_id, setlist_id):
    concert = find_by_id(Concert, concert_id)
    user_setlist = find_by_id(UserSetlist, setlist_id)
    if concert is None:
        flash("El concierto solicitado no existe.", "error")
        return redirect(url_for("concerts.list_concerts"))
    if user_setlist is None or user_setlist.concert_id != concert.id:
        flash("La setlist solicitada no existe.", "error")
        return redirect(url_for("concerts.detail_concert", concert_id=concert.id))

    existing_like = find_first(
        SetlistLike,
        lambda item: item.user_setlist_id == user_setlist.id and item.user_id == current_user.id,
    )
    if existing_like:
        delete(existing_like)
        flash("Like retirado.", "success")
    else:
        save(SetlistLike(user_setlist.id, current_user.id))
        flash("Like guardado.", "success")

    if request.form.get("next_view") == "concert":
        return redirect(url_for("concerts.detail_concert", concert_id=concert.id))
    return redirect(url_for("concerts.detail_user_setlist", concert_id=concert.id, setlist_id=user_setlist.id))
