from flask import Flask, flash, redirect, render_template, url_for
from flask_login import LoginManager
from redis.exceptions import ConnectionError as RedisConnectionError

from model import User
from storage import find_by_id
from views.artists import artists_bp
from views.auth import auth_bp
from views.concerts import concerts_bp
from views.songs import songs_bp
from views.venues import venues_bp


def create_app():
    """Application factory used by Flask and tests."""
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "change-me-in-production"

    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Inicia sesión para continuar."
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return find_by_id(User, user_id)

    app.register_blueprint(auth_bp)
    app.register_blueprint(artists_bp)
    app.register_blueprint(venues_bp)
    app.register_blueprint(songs_bp)
    app.register_blueprint(concerts_bp)

    @app.route("/")
    def index():
        return redirect(url_for("artists.list_artists"))

    @app.errorhandler(404)
    def page_not_found(_error):
        return render_template("errors/404.html"), 404

    @app.errorhandler(500)
    def unexpected_error(_error):
        flash("Ha ocurrido un error inesperado. Puedes seguir navegando por la aplicación.", "error")
        return render_template("errors/500.html"), 500

    @app.errorhandler(RedisConnectionError)
    def redis_connection_error(_error):
        flash("No se pudo conectar con Redis. Arranca redis-server y vuelve a intentarlo.", "error")
        return render_template("errors/redis.html"), 503

    return app


app = create_app()
