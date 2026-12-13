from flask import Flask, jsonify
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from werkzeug.exceptions import HTTPException
from flask_cors import CORS
from dotenv import load_dotenv
import os
from models import db
from routes.heritage import heritage_bp

load_dotenv()

app = Flask(__name__)

# Configuration
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize extensions
db.init_app(app)
CORS(app)

# Register blueprints
app.register_blueprint(heritage_bp, url_prefix="/api")

# Health API
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "message": "Aasha API is running"
    }), 200


# Database connection API
@app.route("/api/health/db", methods=["GET"])
def database_health():
    try:
        db.session.execute(text("SELECT 1"))
        return jsonify({
            "status": "healthy",
            "database": "connected"
        }), 200

    except Exception:
        db.session.rollback()
        return jsonify({
            "status": "unhealthy",
            "database": "disconnected"
        }), 503


# 404 - Not Found
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "status": "error",
        "message": "Resource not found"
    }), 404


# 405 - Method Not Allowed
@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({
        "status": "error",
        "message": "HTTP method not allowed"
    }), 405


# 503 - Database Unavailable
@app.errorhandler(SQLAlchemyError)
def database_error(error):
    db.session.rollback()
    app.logger.error("Database error: %s", error)
    return jsonify({
        "status": "error",
        "message": "Database operation failed"
    }), 503


# 500 - Internal Server Error
@app.errorhandler(500)
def internal_server_error(error):
    app.logger.error("Internal server error: %s", error)
    return jsonify({
        "status": "error",
        "message": "An unexpected server error occurred"
    }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )