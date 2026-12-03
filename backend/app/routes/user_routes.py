
from flask import Blueprint, jsonify, request
from uuid import UUID

from app.extensions import db
from app.models.user import User

user_bp = Blueprint("users", __name__)


# GET - Retrieve all users
@user_bp.route("/api/users", methods=["GET"])
def get_users():

    users = User.query.order_by(
        User.created_at.desc()
    ).all()

    results = []

    for user in users:
        results.append({
            "id": str(user.id),
            "cognito_sub": user.cognito_sub,
            "email": user.email,
            "preferred_language": user.preferred_language,
            "created_at": user.created_at.isoformat() if user.created_at else None,
            "updated_at": user.updated_at.isoformat() if user.updated_at else None
        })

    return jsonify({
        "status": "success",
        "count": len(results),
        "data": results
    }), 200


# GET - Retrieve a single user by ID
@user_bp.route("/api/users/<user_id>", methods=["GET"])
def get_user(user_id):

    try:
        user_uuid = UUID(user_id)
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid user ID"
        }), 400

    user = User.query.get(user_uuid)

    if user is None:
        return jsonify({
            "status": "error",
            "message": "User not found"
        }), 404

    result = {
        "id": str(user.id),
        "cognito_sub": user.cognito_sub,
        "email": user.email,
        "preferred_language": user.preferred_language,
        "created_at": user.created_at.isoformat() if user.created_at else None,
        "updated_at": user.updated_at.isoformat() if user.updated_at else None
    }

    return jsonify({
        "status": "success",
        "data": result
    }), 200


# POST - Create a new user
@user_bp.route("/api/users", methods=["POST"])
def create_user():

    # Check whether request contains JSON
    if not request.is_json:
        return jsonify({
            "status": "error",
            "message": "Request must contain JSON data"
        }), 415

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "JSON data must be an object"
        }), 400

    # Validate required fields
    cognito_sub = data.get("cognito_sub")
    email = data.get("email")

    if not isinstance(cognito_sub, str) or not cognito_sub.strip():
        return jsonify({
            "status": "error",
            "message": "Cognito sub is required"
        }), 400

    if not isinstance(email, str) or not email.strip():
        return jsonify({
            "status": "error",
            "message": "Email is required"
        }), 400

    cognito_sub = cognito_sub.strip()
    email = email.strip()

    # Check duplicate Cognito sub
    existing_user = User.query.filter_by(
        cognito_sub=cognito_sub
    ).first()

    if existing_user:
        return jsonify({
            "status": "error",
            "message": "Cognito sub already exists"
        }), 409

    # Check duplicate email
    existing_user = User.query.filter_by(
        email=email
    ).first()

    if existing_user:
        return jsonify({
            "status": "error",
            "message": "Email already exists"
        }), 409

    # Validate preferred language
    preferred_language = data.get("preferred_language")

    if preferred_language is not None:
        if not isinstance(preferred_language, str) or not preferred_language.strip():
            return jsonify({
                "status": "error",
                "message": "Preferred language must be a non-empty string or null"
            }), 400

        preferred_language = preferred_language.strip()

        if len(preferred_language) > 5:
            return jsonify({
                "status": "error",
                "message": "Preferred language must not exceed 5 characters"
            }), 400

    # Create user object
    user = User(
        cognito_sub=cognito_sub,
        email=email,
        preferred_language=preferred_language
    )

    try:
        db.session.add(user)
        db.session.commit()

    except Exception:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "message": "Failed to create user"
        }), 500

    # Return newly created user
    return jsonify({
        "status": "success",
        "message": "User created successfully",
        "data": {
            "id": str(user.id),
            "cognito_sub": user.cognito_sub,
            "email": user.email,
            "preferred_language": user.preferred_language,
            "created_at": user.created_at.isoformat() if user.created_at else None,
            "updated_at": user.updated_at.isoformat() if user.updated_at else None
        }
    }), 201


# PUT - Update an existing user
@user_bp.route("/api/users/<user_id>", methods=["PUT"])
def update_user(user_id):

    # Check whether request contains JSON
    if not request.is_json:
        return jsonify({
            "status": "error",
            "message": "Request must contain JSON data"
        }), 415

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "JSON data must be an object"
        }), 400

    # Validate user ID
    try:
        user_uuid = UUID(user_id)
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid user ID"
        }), 400

    # Find existing user
    user = User.query.get(user_uuid)

    if user is None:
        return jsonify({
            "status": "error",
            "message": "User not found"
        }), 404

    # Validate and update Cognito sub
    if "cognito_sub" in data:

        cognito_sub = data["cognito_sub"]

        if not isinstance(cognito_sub, str) or not cognito_sub.strip():
            return jsonify({
                "status": "error",
                "message": "Cognito sub cannot be empty"
            }), 400

        cognito_sub = cognito_sub.strip()

        existing_user = User.query.filter(
            User.cognito_sub == cognito_sub,
            User.id != user_uuid
        ).first()

        if existing_user:
            return jsonify({
                "status": "error",
                "message": "Cognito sub already exists"
            }), 409

        user.cognito_sub = cognito_sub

    # Validate and update email
    if "email" in data:

        email = data["email"]

        if not isinstance(email, str) or not email.strip():
            return jsonify({
                "status": "error",
                "message": "Email cannot be empty"
            }), 400

        email = email.strip()

        existing_user = User.query.filter(
            User.email == email,
            User.id != user_uuid
        ).first()

        if existing_user:
            return jsonify({
                "status": "error",
                "message": "Email already exists"
            }), 409

        user.email = email

    # Update preferred language
    if "preferred_language" in data:

        language = data["preferred_language"]

        if language is not None:

            if not isinstance(language, str) or not language.strip():
                return jsonify({
                    "status": "error",
                    "message": "Preferred language must be a non-empty string or null"
                }), 400

            language = language.strip()

            if len(language) > 5:
                return jsonify({
                    "status": "error",
                    "message": "Preferred language must not exceed 5 characters"
                }), 400

        user.preferred_language = language

    # Save changes
    try:
        db.session.commit()

    except Exception:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "message": "Failed to update user"
        }), 500

    # Return updated user
    return jsonify({
        "status": "success",
        "message": "User updated successfully",
        "data": {
            "id": str(user.id),
            "cognito_sub": user.cognito_sub,
            "email": user.email,
            "preferred_language": user.preferred_language,
            "created_at": user.created_at.isoformat() if user.created_at else None,
            "updated_at": user.updated_at.isoformat() if user.updated_at else None
        }
    }), 200


# DELETE - Delete an existing user
@user_bp.route("/api/users/<user_id>", methods=["DELETE"])
def delete_user(user_id):

    # Validate user ID
    try:
        user_uuid = UUID(user_id)
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid user ID"
        }), 400

    # Find existing user
    user = User.query.get(user_uuid)

    if user is None:
        return jsonify({
            "status": "error",
            "message": "User not found"
        }), 404

    # Delete user
    try:
        db.session.delete(user)
        db.session.commit()

    except Exception:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "message": "Failed to delete user"
        }), 500

    return jsonify({
        "status": "success",
        "message": "User deleted successfully"
    }), 200
