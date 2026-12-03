
from flask import Blueprint, jsonify, request
from uuid import UUID
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.models.street_artwork import StreetArtwork


street_artwork_bp = Blueprint("street_artworks", __name__)


# Helper function to format artwork data
def format_artwork(artwork):

    return {
        "id": str(artwork.id),
        "recognition_id": artwork.recognition_id,
        "title": artwork.title,
        "short_description": artwork.short_description,
        "artist_name": artwork.artist_name,
        "artist_bio": artwork.artist_bio,
        "story_behind_artwork": artwork.story_behind_artwork,
        "inspiration": artwork.inspiration,
        "intended_message": artwork.intended_message,
        "cultural_context": artwork.cultural_context,
        "artist_contact": artwork.artist_contact,
        "city": artwork.city,
        "country": artwork.country,
        "latitude": float(artwork.latitude) if artwork.latitude is not None else None,
        "longitude": float(artwork.longitude) if artwork.longitude is not None else None,
        "address": artwork.address,
        "created_year": artwork.created_year,
        "created_at": artwork.created_at.isoformat() if artwork.created_at else None
    }


# Fields that contain text
text_fields = [
    "short_description",
    "artist_name",
    "artist_bio",
    "story_behind_artwork",
    "inspiration",
    "intended_message",
    "cultural_context",
    "city",
    "country",
    "address"
]


# 1. GET Method - Retrieve all street artworks

@street_artwork_bp.route("/api/street-artworks", methods=["GET"])
def get_street_artworks():

    artworks = StreetArtwork.query.order_by(
        StreetArtwork.created_at.desc()
    ).all()

    results = []

    for artwork in artworks:
        results.append(format_artwork(artwork))

    return jsonify({
        "status": "success",
        "count": len(results),
        "data": results
    }), 200


# 2. GET Method - Retrieve a single street artwork by ID

@street_artwork_bp.route("/api/street-artworks/<artwork_id>", methods=["GET"])
def get_street_artwork(artwork_id):

    # Validate artwork ID
    try:
        artwork_uuid = UUID(artwork_id)
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid street artwork ID"
        }), 400

    # Find artwork
    artwork = StreetArtwork.query.get(artwork_uuid)

    if artwork is None:
        return jsonify({
            "status": "error",
            "message": "Street artwork not found"
        }), 404

    return jsonify({
        "status": "success",
        "data": format_artwork(artwork)
    }), 200


# 3. POST Method - Create a new street artwork

@street_artwork_bp.route("/api/street-artworks", methods=["POST"])
def create_street_artwork():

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
    recognition_id = data.get("recognition_id")
    title = data.get("title")

    if not isinstance(recognition_id, str) or not recognition_id.strip():
        return jsonify({
            "status": "error",
            "message": "Recognition ID is required"
        }), 400

    if not isinstance(title, str) or not title.strip():
        return jsonify({
            "status": "error",
            "message": "Street artwork title is required"
        }), 400

    recognition_id = recognition_id.strip()
    title = title.strip()

    # Check for duplicate recognition ID
    existing_artwork = StreetArtwork.query.filter_by(
        recognition_id=recognition_id
    ).first()

    if existing_artwork:
        return jsonify({
            "status": "error",
            "message": "Recognition ID already exists"
        }), 409

    # Validate text fields
    for field in text_fields:
        value = data.get(field)

        if value is not None and not isinstance(value, str):
            return jsonify({
                "status": "error",
                "message": f"{field} must be a string or null"
            }), 400

    # Validate artist contact
    artist_contact = data.get("artist_contact")

    if artist_contact is not None and not isinstance(artist_contact, dict):
        return jsonify({
            "status": "error",
            "message": "Artist contact must be a JSON object or null"
        }), 400

    # Validate coordinates
    try:
        latitude = data.get("latitude")
        longitude = data.get("longitude")

        if latitude is not None:
            latitude = float(latitude)

            if not -90 <= latitude <= 90:
                raise ValueError()

        if longitude is not None:
            longitude = float(longitude)

            if not -180 <= longitude <= 180:
                raise ValueError()

    except (ValueError, TypeError):
        return jsonify({
            "status": "error",
            "message": "Invalid latitude or longitude"
        }), 400

    # Validate created year
    created_year = data.get("created_year")

    if created_year is not None:
        if type(created_year) is not int or not 1 <= created_year <= 9999:
            return jsonify({
                "status": "error",
                "message": "Created year must be a valid integer"
            }), 400

    # Create street artwork object
    artwork = StreetArtwork(
        recognition_id=recognition_id,
        title=title,
        short_description=data.get("short_description"),
        artist_name=data.get("artist_name"),
        artist_bio=data.get("artist_bio"),
        story_behind_artwork=data.get("story_behind_artwork"),
        inspiration=data.get("inspiration"),
        intended_message=data.get("intended_message"),
        cultural_context=data.get("cultural_context"),
        artist_contact=artist_contact,
        city=data.get("city"),
        country=data.get("country"),
        latitude=latitude,
        longitude=longitude,
        address=data.get("address"),
        created_year=created_year
    )

    try:
        db.session.add(artwork)
        db.session.commit()

    except IntegrityError:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "message": "Recognition ID already exists"
        }), 409

    except Exception:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "message": "Failed to create street artwork"
        }), 500

    return jsonify({
        "status": "success",
        "message": "Street artwork created successfully",
        "data": format_artwork(artwork)
    }), 201


# 4. PUT Method - Update an existing street artwork

@street_artwork_bp.route("/api/street-artworks/<artwork_id>", methods=["PUT"])
def update_street_artwork(artwork_id):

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

    # Validate artwork ID
    try:
        artwork_uuid = UUID(artwork_id)
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid street artwork ID"
        }), 400

    # Find existing artwork
    artwork = StreetArtwork.query.get(artwork_uuid)

    if artwork is None:
        return jsonify({
            "status": "error",
            "message": "Street artwork not found"
        }), 404

    # Validate recognition ID if provided
    if "recognition_id" in data:

        recognition_id = data["recognition_id"]

        if not isinstance(recognition_id, str) or not recognition_id.strip():
            return jsonify({
                "status": "error",
                "message": "Recognition ID cannot be empty"
            }), 400

        recognition_id = recognition_id.strip()

        existing_artwork = StreetArtwork.query.filter(
            StreetArtwork.recognition_id == recognition_id,
            StreetArtwork.id != artwork_uuid
        ).first()

        if existing_artwork:
            return jsonify({
                "status": "error",
                "message": "Recognition ID already exists"
            }), 409

        artwork.recognition_id = recognition_id

    # Validate title if provided
    if "title" in data:

        title = data["title"]

        if not isinstance(title, str) or not title.strip():
            return jsonify({
                "status": "error",
                "message": "Street artwork title cannot be empty"
            }), 400

        artwork.title = title.strip()

    # Update other text fields
    for field in text_fields:

        if field in data:

            value = data[field]

            if value is not None and not isinstance(value, str):
                return jsonify({
                    "status": "error",
                    "message": f"{field} must be a string or null"
                }), 400

            setattr(
                artwork,
                field,
                value.strip() if value is not None else None
            )

    # Validate and update artist contact
    if "artist_contact" in data:

        artist_contact = data["artist_contact"]

        if artist_contact is not None and not isinstance(artist_contact, dict):
            return jsonify({
                "status": "error",
                "message": "Artist contact must be a JSON object or null"
            }), 400

        artwork.artist_contact = artist_contact

    # Validate and update coordinates
    try:

        if "latitude" in data:

            latitude = data["latitude"]

            if latitude is not None:
                latitude = float(latitude)

                if not -90 <= latitude <= 90:
                    raise ValueError()

            artwork.latitude = latitude

        if "longitude" in data:

            longitude = data["longitude"]

            if longitude is not None:
                longitude = float(longitude)

                if not -180 <= longitude <= 180:
                    raise ValueError()

            artwork.longitude = longitude

    except (ValueError, TypeError):
        return jsonify({
            "status": "error",
            "message": "Invalid latitude or longitude"
        }), 400

    # Validate and update created year
    if "created_year" in data:

        created_year = data["created_year"]

        if created_year is not None:
            if type(created_year) is not int or not 1 <= created_year <= 9999:
                return jsonify({
                    "status": "error",
                    "message": "Created year must be a valid integer"
                }), 400

        artwork.created_year = created_year

    # Save changes to PostgreSQL
    try:
        db.session.commit()

    except IntegrityError:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "message": "Recognition ID already exists"
        }), 409

    except Exception:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "message": "Failed to update street artwork"
        }), 500

    return jsonify({
        "status": "success",
        "message": "Street artwork updated successfully",
        "data": format_artwork(artwork)
    }), 200


# 5. DELETE Method - Delete an existing street artwork

@street_artwork_bp.route("/api/street-artworks/<artwork_id>", methods=["DELETE"])
def delete_street_artwork(artwork_id):

    # Validate artwork ID
    try:
        artwork_uuid = UUID(artwork_id)
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid street artwork ID"
        }), 400

    # Find existing artwork
    artwork = StreetArtwork.query.get(artwork_uuid)

    if artwork is None:
        return jsonify({
            "status": "error",
            "message": "Street artwork not found"
        }), 404

    # Delete artwork
    try:
        db.session.delete(artwork)
        db.session.commit()

    except Exception:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "message": "Failed to delete street artwork"
        }), 500

    return jsonify({
        "status": "success",
        "message": "Street artwork deleted successfully"
    }), 200
