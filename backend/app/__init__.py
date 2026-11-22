import os
from dotenv import load_dotenv
from flask import Flask

from app.extensions import db, migrate


def create_app():
    load_dotenv()

    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    from app import models

    migrate.init_app(app, db, directory="../database/migrations")

    from app.routes import main_bp
    app.register_blueprint(main_bp)

    return app