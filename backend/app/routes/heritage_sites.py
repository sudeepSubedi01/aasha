from flask import Blueprint, jsonify, request
from uuid import UUID

from app.models.heritage_site import HeritageSite

heritage_bp = Blueprint("heritage_sites", __name__)

@heritage_bp.route("/api/heritage-sites", methods=["GET"])
def get_heritage_sites():

    heritage_sites = HeritageSite.query.order_by(
        HeritageSite.created_at.desc()
    ).all()

    results = []

    for site in heritage_sites:
        results.append({
            "id": str(site.id),
            "recognition_id": site.recognition_id,
            "name": site.name,
            "short_description": site.short_description,
            "historical_background": site.historical_background,
            "cultural_significance": site.cultural_significance,
            "architectural_overview": site.architectural_overview,
            "visitor_information": site.visitor_information,
            "city": site.city,
            "country": site.country,
            "latitude": float(site.latitude) if site.latitude is not None else None,
            "longitude": float(site.longitude) if site.longitude is not None else None,
            "address": site.address,
            "created_at": site.created_at.isoformat() if site.created_at else None
        })

    return jsonify({
        "status": "success",
        "count": len(results),
        "data": results
    }), 200


# to retrive the single heritage site by ID
@heritage_bp.route("/api/heritage-sites/<site_id>", methods=["GET"])

def get_heritage_site(site_id):

    try:
        site_uuid = UUID(site_id)
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid heritage site ID"
        }), 400

    site = HeritageSite.query.get(site_uuid)

    if site is None:
        return jsonify({
            "status": "error",
            "message": "Heritage site not found"
        }), 404

    result = {
        "id": str(site.id),
        "recognition_id": site.recognition_id,
        "name": site.name,
        "short_description": site.short_description,
        "historical_background": site.historical_background,
        "cultural_significance": site.cultural_significance,
        "architectural_overview": site.architectural_overview,
        "visitor_information": site.visitor_information,
        "city": site.city,
        "country": site.country,
        "latitude": float(site.latitude) if site.latitude is not None else None,
        "longitude": float(site.longitude) if site.longitude is not None else None,
        "address": site.address,
        "created_at": site.created_at.isoformat() if site.created_at else None
    }

    return jsonify({
        "status": "success",
        "data": result
    }), 200


# For POST Method
from app.extensions import db

@heritage_bp.route("/api/heritage-sites", methods=["POST"])
def create_heritage_site():

    #check whether the request contains json
    if not request.is_json:
        return jsonify({
            "status": "error",
            "message": "Request must contain JSON data"
        }), 415

    data = request.get_json()

    #Validate required fields
    recognition_id = data.get("recognition_id")
    name = data.get("name")

    if not isinstance(recognition_id, str) or not recognition_id.strip():
        return jsonify({
            "status": "error",
            "message": "Recognition ID is required"
        }), 400

    if not isinstance(name, str) or not name.strip():
        return jsonify({
            "status": "error",
            "message": "Heritage site name is required."
        }), 400

    recognition_id = recognition_id.strip()
    name = name.strip()

    #Checking for duplicate recognition ID
    existing_site = HeritageSite.query.filter_by(
        recognition_id=recognition_id
    ).first()

    if existing_site:
        return jsonify({
            "status": "error",
            "message": "Recognition ID already exists"
        }), 409

    #validate coordinate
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
            "message": "Invalid Latitude or Longitude"
        }), 400

    #Create heritage site object
    site = HeritageSite(
        recognition_id=recognition_id,
        name=name,
        short_description=data.get("short_description"),
        historical_background=data.get("historical_background"),
        cultural_significance=data.get("cultural_significance"),
        architectural_overview=data.get("architectural_overview"),
        visitor_information=data.get("visitor_information"),
        city=data.get("city"),
        country=data.get("country"),
        latitude=latitude,
        longitude=longitude,
        address=data.get("address")
    )

    try:
        db.session.add(site)
        db.session.commit()

    except Exception:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "message": "Failed to create heritage site"
        }), 500

    # Return newly created heritage site
    return jsonify({
        "status": "success",
        "message": "Heritage site created successfully",
        "data": {
            "id": str(site.id),
            "recognition_id": site.recognition_id,
            "name": site.name,
            "short_description": site.short_description,
            "historical_background": site.historical_background,
            "cultural_significance": site.cultural_significance,
            "architectural_overview": site.architectural_overview,
            "visitor_information": site.visitor_information,
            "city": site.city,
            "country": site.country,
            "latitude": float(site.latitude) if site.latitude is not None else None,
            "longitude": float(site.longitude) if site.longitude is not None else None,
            "address": site.address,
            "created_at": site.created_at.isoformat() if site.created_at else None
        }
    }), 201


# PUT Method - update an existing heritage sites

@heritage_bp.route("/api/heritage-sites/<site_id>", methods=["PUT"])
def update_heritage_site(site_id):

    #1. check whether the request contains JSON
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

    #2 Validate the heritage site ID
    try:
        site_uuid = UUID(site_id)
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid heritage site ID"
        }), 400

    #3 Find the existing heritage site
    site = HeritageSite.query.get(site_uuid)

    if site is None:
        return jsonify({
            "status": "error",
            "message": "Heritage site not found"
        }), 404

    #4. Validate recognition ID if provided
    if "recognition_id" in data:
        recognition_id = data["recognition_id"]

        if not isinstance(recognition_id, str) or not recognition_id.strip():
            return jsonify({
                "status": "error",
                "message": "Recognition ID cannot be empty"
            }), 400

        recognition_id = recognition_id.strip()

        existing_site = HeritageSite.query.filter(
            HeritageSite.recognition_id == recognition_id,
            HeritageSite.id != site_uuid
        ).first()

        if existing_site:
            return jsonify({
                "status": "error",
                "message": "Recognition ID already exists"
            }), 409

        site.recognition_id = recognition_id

    #5. Validate name if provided
    if "name" in data:
        name = data["name"]

        if not isinstance(name, str) or not name.strip():
            return jsonify({
                "status": "error",
                "message": "Heritage site name cannot be empty"
            }), 400

        site.name = name.strip()

    #6. Update other text fields if provided
    text_fields = [
        "short_description",
        "historical_background",
        "cultural_significance",
        "architectural_overview",
        "visitor_information",
        "city",
        "country",
        "address"
    ]

    for field in text_fields:
        if field in data:
            value = data[field]

            if value is not None and not isinstance(value, str):
                return jsonify({
                    "status": "error",
                    "message": f"{field} must be a string or null"
                }), 400

            setattr(site, field, value.strip() if value is not None else None)

    #7. Validate and update coordinates
    try:
        if "latitude" in data:
            latitude = data["latitude"]

            if latitude is not None:
                latitude = float(latitude)

                if not -90 <= latitude <= 90:
                    raise ValueError()

            site.latitude = latitude

        if "longitude" in data:
            longitude = data["longitude"]

            if longitude is not None:
                longitude = float(longitude)

                if not -180 <= longitude <= 180:
                    raise ValueError()

            site.longitude = longitude

    except (ValueError, TypeError):
        return jsonify({
            "status": "error",
            "message": "Invalid latitude or longitude"
        }), 400

    #8. Save changes to postgressql
    try:
        db.session.commit()

    except Exception:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "message": "Failed to update heritage site"
        }), 500

    #9. Return updated heritage site
    return jsonify({
        "status": "success",
        "message": "Heritage site updated successfully",
        "data": {
            "id": str(site.id),
            "recognition_id": site.recognition_id,
            "name": site.name,
            "short_description": site.short_description,
            "historical_background": site.historical_background,
            "cultural_significance": site.cultural_significance,
            "architectural_overview": site.architectural_overview,
            "visitor_information": site.visitor_information,
            "city": site.city,
            "country": site.country,
            "latitude": float(site.latitude) if site.latitude is not None else None,
            "longitude": float(site.longitude) if site.longitude is not None else None,
            "address": site.address,
            "created_at": site.created_at.isoformat() if site.created_at else None
        }
    }), 200


# DELETE Method - Delete an existing heritage site 
@heritage_bp.route("/api/heritage-sites/<site_id>", methods=["DELETE"])
def delete_heritage_site(site_id):

    #1. Validate the heritage site ID
    try:
        site_uuid = UUID(site_id)
    except ValueError:
        return jsonify({
            "status": "error",
            "message": "Invalid heritage site ID"
        }), 400

    # 2. Find the existing heritage site
    site = HeritageSite.query.get(site_uuid)

    if site is None:
        return jsonify({
            "status": "error",
            "message": "Heritage site not found"
        }), 404

    # 3. Delete the heritage site
    try:
        db.session.delete(site)
        db.session.commit()

    except Exception:
        db.session.rollback()

        return jsonify({
            "status": "error",
            "message": "Failed to delete heritage site"
        }), 500

    # 4. Return success response
    return jsonify({
        "status": "success",
        "message": "Heritage site deleted successfully"
    }), 200
