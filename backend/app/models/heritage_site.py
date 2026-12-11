import uuid

from app.extensions import db

class HeritageSite(db.Model):
    __tablename__ = "heritage_sites"

    id = db.Column(
        db.Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    recognition_id = db.Column(
        db.String,
        nullable=False,
        unique=True
    )

    name = db.Column(
        db.String,
        nullable=False
    )

    short_description = db.Column(db.Text)
    historical_background = db.Column(db.Text)
    cultural_significance = db.Column(db.Text)
    architectural_overview = db.Column(db.Text)
    visitor_information = db.Column(db.Text)

    city = db.Column(db.String)
    country = db.Column(db.String)

    latitude = db.Column(db.Numeric)
    longitude = db.Column(db.Numeric)

    address = db.Column(db.String)

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.func.now()
    )