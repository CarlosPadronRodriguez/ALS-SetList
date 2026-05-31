from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from model import Concert, Venue
from storage import all_of, delete, find_by_id, save
from views.forms import FormError, optional, optional_int, required
from views.permissions import ensure_admin

venues_bp = Blueprint("venues", __name__, url_prefix="/venues")


@venues_bp.route("/")
def list_venues():
    query = request.args.get("q", "").strip()
    venues = all_of(Venue)
    if query:
        query_norm = query.casefold()
        venues = [
            venue for venue in venues
            if query_norm in venue.name.casefold()
            or query_norm in venue.city.casefold()
            or query_norm in venue.country.casefold()
        ]
    return render_template("venues/list.html", venues=venues, query=query)


@venues_bp.route("/new", methods=["GET", "POST"])
@login_required
def create_venue():
    try:
        ensure_admin()
    except PermissionError as exc:
        flash(str(exc), "error")
        return redirect(url_for("venues.list_venues"))

    if request.method == "POST":
        try:
            venue = Venue(
                required(request.form, "name", "nombre"),
                required(request.form, "city", "ciudad"),
                optional(request.form, "country"),
                optional_int(request.form, "capacity", "aforo"),
                current_user.id,
            )
            save(venue)
            flash("Recinto creado correctamente.", "success")
            return redirect(url_for("venues.detail_venue", venue_id=venue.id))
        except FormError as exc:
            flash(str(exc), "error")

    return render_template("venues/form.html", venue=None)


@venues_bp.route("/<venue_id>")
def detail_venue(venue_id):
    venue = find_by_id(Venue, venue_id)
    if venue is None:
        flash("El recinto solicitado no existe.", "error")
        return redirect(url_for("venues.list_venues"))

    concerts = sorted(
        [concert for concert in all_of(Concert) if concert.venue_id == venue.id],
        key=lambda concert: concert.concert_date,
    )
    return render_template("venues/detail.html", venue=venue, concerts=concerts)


@venues_bp.route("/<venue_id>/edit", methods=["GET", "POST"])
@login_required
def edit_venue(venue_id):
    venue = find_by_id(Venue, venue_id)
    if venue is None:
        flash("El recinto solicitado no existe.", "error")
        return redirect(url_for("venues.list_venues"))
    try:
        ensure_admin()
    except PermissionError as exc:
        flash(str(exc), "error")
        return redirect(url_for("venues.detail_venue", venue_id=venue.id))

    if request.method == "POST":
        try:
            venue.name = required(request.form, "name", "nombre")
            venue.city = required(request.form, "city", "ciudad")
            venue.country = optional(request.form, "country")
            venue.capacity = optional_int(request.form, "capacity", "aforo")
            save(venue)
            flash("Recinto actualizado correctamente.", "success")
            return redirect(url_for("venues.detail_venue", venue_id=venue.id))
        except FormError as exc:
            flash(str(exc), "error")
        except PermissionError as exc:
            flash(str(exc), "error")
            return redirect(url_for("venues.detail_venue", venue_id=venue.id))

    return render_template("venues/form.html", venue=venue)


@venues_bp.route("/<venue_id>/delete", methods=["POST"])
@login_required
def delete_venue(venue_id):
    venue = find_by_id(Venue, venue_id)
    if venue is None:
        flash("El recinto ya no existe.", "error")
        return redirect(url_for("venues.list_venues"))

    try:
        ensure_admin()
    except PermissionError as exc:
        flash(str(exc), "error")
        return redirect(url_for("venues.detail_venue", venue_id=venue.id))

    concerts = [concert for concert in all_of(Concert) if concert.venue_id == venue.id]
    if concerts:
        flash("No se puede borrar un recinto con conciertos asociados. Edita o elimina esos conciertos primero.", "error")
        return redirect(url_for("venues.detail_venue", venue_id=venue.id))

    delete(venue)
    flash("Recinto eliminado correctamente.", "success")
    return redirect(url_for("venues.list_venues"))
