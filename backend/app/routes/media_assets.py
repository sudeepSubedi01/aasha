
from flask import Blueprint, jsonify, request
from uuid import UUID
from app.extensions import db

from app.models.media_asset import MediaAsset


media_bp = Blueprint("media_assets", __name__)


# GET all media assets
@media_bp.route("/api/media-assets", methods=["GET"])
def get_media_assets():

    media_assets = MediaAsset.query.order_by(
        MediaAsset.created_at.desc()
    ).all()

    results = []

    for media in media_assets:
        results.append({
            "id": str(media.id),
            "heritage_site_id": str(media.heritage_site_id) if media.heritage_site_id else None,
            "street_artwork_id": str(media.street_artwork_id) if media.street_artwork_id else None,
            "media_type": media.media_type,
            "media_category": media.media_category,
            "s3_key": media.s3_key,
            "caption": media.caption,
            "credit": media.credit,
            "created_at": media.created_at.isoformat() if media.created_at else None
        })

    return jsonify({
        "status": "success",
        "count": len(results),
        "data": results
    }), 200


# GET a single media asset by ID
@media_bp.route("/api/media-assets/<media_id>", methods=["GET"])
def get_media_asset(media_id):

    try:
        media_uuid = UUID(media_id)
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid media asset ID"
        }), 400

    media = MediaAsset.query.get(media_uuid)

    if media is None:
        return jsonify({
            "status": "error",
            "message": "Media asset not found"
        }), 404

    result = {
        "id": str(media.id),
        "heritage_site_id": str(media.heritage_site_id) if media.heritage_site_id else None,
        "street_artwork_id": str(media.street_artwork_id) if media.street_artwork_id else None,
        "media_type": media.media_type,
        "media_category": media.media_category,
        "s3_key": media.s3_key,
        "caption": media.caption,
        "credit": media.credit,
        "created_at": media.created_at.isoformat() if media.created_at else None
    }

    return jsonify({
        "status": "success",
        "data": result
    }), 200


# POST Method - create a new media asset
@media_bp.route("/api/media-assets", methods=["POST"])
def create_media_asset():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Request body must contain JSON data"
        }), 400

    #Validate required fields
    required_fields = ["media_type", "s3_key"]

    for field in required_fields:
        if not data.get(field):
            return jsonify({
                "status": "error",
                "message": f"{field} is required"
            }), 400

    heritage_site_id = data.get("heritage_site_id")
    street_artwork_id = data.get("street_artwork_id")

    #A media asset must belong to one parent (1:N relationship between heritage-site and street-artworks)
    if bool(heritage_site_id) == bool(street_artwork_id):
        return jsonify({
            "status": "error",
            "message": "Provide either heritage_site_id or street_artwork_id, not both"
        }), 400

    #Validate and convert parent UUID
    try:
        if heritage_site_id:
            heritage_site_id = UUID(heritage_site_id)
        if street_artwork_id:
            street_artwork_id = UUID(street_artwork_id)

    except (ValueError, TypeError, ArithmeticError):
        return jsonify({
            "status": "error",
            "message": "Invalid parent ID"
        }), 400

    #Create MediaAsset object
    media = MediaAsset(
        heritage_site_id=heritage_site_id,
        street_artwork_id=street_artwork_id,
        media_type=data["media_type"],
        media_category=data.get("media_category"),
        s3_key=data["s3_key"],
        caption=data.get("caption"),
        credit=data.get("credit")
    )

    try:
        db.session.add(media)
        db.session.commit()

    except Exception:
        db.session.rollback()
        return jsonify({
            "status": "error",
            "message": "Failed to create media asset"
        }), 500

    return jsonify({
        "status": "success",
        "message": "Media asset created successfully",
        "data": {
            "id": str(media.id),
            "heritage_site_id": str(media.heritage_site_id) if media.heritage_site_id else None,
            "street_artwork_id": str(media.street_artwork_id) if media.street_artwork_id else None,
            "media_type": media.media_type,
            "media_category": media.media_category,
            "s3_key": media.s3_key,
            "caption": media.caption,
            "credit": media.credit,
            "created_at": media.created_at.isoformat() if media.created_at else None
        }
    }), 201

# PUT Method - Update an existing meda asset
@media_bp.route("/api/media-assets/<media_id>", methods=["PUT"])
def update_media_asset(media_id):
    #Validate UUID
    try:
        media_uuid = UUID(media_id)
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid media asset ID"
        }), 400

    #find existing media asset
    media = MediaAsset.query.get(media_uuid)

    if media is None:
        return jsonify({
            "status": "error",
            "message": "Media asset not found"
        }), 404

    data = request.get_json()

    if not isinstance(data, dict) or not data:
        return jsonify({
            "status": "error",
            "message": "Request body must contain JSON data"
        }), 400

    #Update only the fields provided
    allowed_fields = [
        "media_type",
        "media_category",
        "s3_key",
        "caption",
        "credit"
    ]

    for field in allowed_fields:
        if field in data:
            if field in ["media_type", "s3_key"] and not data[field]:
                return jsonify({
                    "status": "error",
                    "message": f"{field} cannot be empty"
                }), 400

            setattr(media, field, data[field])

    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        return jsonify({
            "status": "error",
            "message": "Failed to update media asset"
        }), 500

    return jsonify({
        "status": "success",
        "message": "Media asset updated successfully",
        "data": {
            "id": str(media.id),
            "heritage_site_id": str(media.heritage_site_id) if media.heritage_site_id else None,
            "street_artwork_id": str(media.street_artwork_id) if media.street_artwork_id else None,
            "media_type": media.media_type,
            "media_category": media.media_category,
            "s3_key": media.s3_key,
            "caption": media.caption,
            "credit": media.credit,
            "created_at": media.created_at.isoformat() if media.created_at else None
        }
    }), 200


#DELETE Method- Remove a media asset
@media_bp.route("/api/media-assets/<media_id>", methods=["DELETE"])
def delete_media_asset(media_id):
    #Validate UUID
    try:
        media_uuid = UUID(media_id)
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid media asset ID"
        }), 400

    # Find existing media asset
    media = MediaAsset.query.get(media_uuid)

    if media is None:
        return jsonify({
            "status": "error",
            "message": "Media asset not found"
        }), 404

    try:
        db.session.delete(media)
        db.session.commit()

    except Exception:
        db.session.rollback()
        return jsonify({
            "status": "error",
            "message": "Failed to delete media asset"
        }), 500

    return jsonify({
        "status": "success",
        "message": "Media asset deleted successfully"
    }), 200
