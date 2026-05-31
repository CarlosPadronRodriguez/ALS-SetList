from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from model import Artist, Concert, SetlistItem, SetlistLike, User, UserSetlist, Venue
from storage import all_of, find_first, save
from views.forms import FormError, required

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """Register a new user when the email is not already in use."""
    if current_user.is_authenticated:
        return redirect(url_for("index"))
    if request.method == "POST":
        try:
            name = required(request.form, "name", "nombre")
            email = required(request.form, "email", "email").lower()
            password = required(request.form, "password", "contraseña")
            if len(password) < 6:
                raise FormError("La contraseña debe tener al menos 6 caracteres.")
            if find_first(User, lambda user: user.email == email):
                raise FormError("Ya existe un usuario con ese email.")
            user = save(User(name, email, password, is_admin=not all_of(User)))
            login_user(user)
            flash("Cuenta creada correctamente.", "success")
            return redirect(url_for("index"))
        except FormError as exc:
            flash(str(exc), "error")
    return render_template("auth/register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Authenticate a user through Flask-Login."""
    if current_user.is_authenticated:
        return redirect(url_for("index"))
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        user = find_first(User, lambda item: item.email == email)
        if user and user.check_password(password):
            login_user(user)
            flash("Sesión iniciada correctamente.", "success")
            return redirect(request.args.get("next") or url_for("index"))
        flash("Email o contraseña incorrectos.", "error")
    return render_template("auth/login.html")


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    """Close the current session."""
    logout_user()
    flash("Sesión cerrada.", "success")
    return redirect(url_for("index"))


@auth_bp.route("/likes")
@login_required
def liked_setlists():
    """Show the setlists liked by the current user."""
    liked_ids = {
        like.user_setlist_id
        for like in all_of(SetlistLike)
        if like.user_id == current_user.id
    }
    user_setlists = [item for item in all_of(UserSetlist) if item.id in liked_ids]
    concerts = {concert.id: concert for concert in all_of(Concert)}
    artists = {artist.id: artist for artist in all_of(Artist)}
    venues = {venue.id: venue for venue in all_of(Venue)}
    users = {user.id: user for user in all_of(User)}
    all_likes = all_of(SetlistLike)
    likes_by_setlist = {
        user_setlist.id: sum(1 for like in all_likes if like.user_setlist_id == user_setlist.id)
        for user_setlist in user_setlists
    }
    items_by_setlist = {
        user_setlist.id: [
            item for item in all_of(SetlistItem)
            if getattr(item, "user_setlist_id", None) == user_setlist.id
        ]
        for user_setlist in user_setlists
    }
    user_setlists = sorted(
        user_setlists,
        key=lambda item: (likes_by_setlist.get(item.id, 0), item.created_at),
        reverse=True,
    )
    return render_template(
        "auth/likes.html",
        user_setlists=user_setlists,
        concerts=concerts,
        artists=artists,
        venues=venues,
        users=users,
        likes_by_setlist=likes_by_setlist,
        items_by_setlist=items_by_setlist,
    )


@auth_bp.route("/my-setlists")
@login_required
def my_setlists():
    """Show the setlists created by the current user."""
    user_setlists = [
        item for item in all_of(UserSetlist)
        if item.user_id == current_user.id
    ]
    concerts = {concert.id: concert for concert in all_of(Concert)}
    artists = {artist.id: artist for artist in all_of(Artist)}
    venues = {venue.id: venue for venue in all_of(Venue)}
    users = {user.id: user for user in all_of(User)}
    all_likes = all_of(SetlistLike)
    likes_by_setlist = {
        user_setlist.id: sum(1 for like in all_likes if like.user_setlist_id == user_setlist.id)
        for user_setlist in user_setlists
    }
    items_by_setlist = {
        user_setlist.id: [
            item for item in all_of(SetlistItem)
            if getattr(item, "user_setlist_id", None) == user_setlist.id
        ]
        for user_setlist in user_setlists
    }
    user_setlists = sorted(
        user_setlists,
        key=lambda item: item.created_at,
        reverse=True,
    )
    return render_template(
        "auth/my_setlists.html",
        user_setlists=user_setlists,
        concerts=concerts,
        artists=artists,
        venues=venues,
        users=users,
        likes_by_setlist=likes_by_setlist,
        items_by_setlist=items_by_setlist,
    )
