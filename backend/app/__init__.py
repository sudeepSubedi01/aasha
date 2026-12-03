from flask import Flask
from flask_cors import CORS

from app.config import Config
from app.extensions import db, migrate


def create_app():
    app = Flask(__name__)

    # Load application configuration
    app.config.from_object(Config)

    # Enable frontend communication
    CORS(app)

    # for initializing extensions
    db.init_app(app)


    # importing models from app so Flask-migrate can discover them
    from app import models

    migrate.init_app(app, db)

    #Register API routes
    from app.routes.health import health_bp
    from app.routes.heritage_sites import heritage_bp
    from app.routes.media_assets import media_bp
    from app.routes.street_artworks import street_artwork_bp
    from app.routes.user_routes import user_bp

    app.register_blueprint(health_bp)
    app.register_blueprint(heritage_bp)
    app.register_blueprint(media_bp)
    app.register_blueprint(street_artwork_bp)
    app.register_blueprint(user_bp)

    @app.route("/")
    def home():
        return {
            "message": "CBR Heritage API is running!",
            "status": "success"
        }

    return app