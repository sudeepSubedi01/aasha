from flask import Blueprint, jsonify
from models.heritage_site import HeritageSite

heritage_bp = Blueprint("heritage", __name__)

# Get all heritage sites
@heritage_bp.route("/heritage", methods=["GET"])
def get_heritage_sites():
    sites = HeritageSite.query.order_by(HeritageSite.name).all()
    return jsonify({
        "count": len(sites),
        "heritage_sites": [site.to_dict() for site in sites]
    }), 200


# Get a heritage site by recognition ID
@heritage_bp.route("/heritage/<string:recognition_id>", methods=["GET"])
def get_heritage_site(recognition_id):
    site = HeritageSite.query.filter_by(
        recognition_id=recognition_id
    ).first()
    if site is None:
        return jsonify({
            "error": "Heritage site not found"
        }), 404
    return jsonify(site.to_dict()), 200