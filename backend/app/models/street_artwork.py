import uuid

from app.extensions import db
from sqlalchemy.dialects.postgresql import JSONB

class StreetArtwork(db.Model):

    __tablename__ = "street_artworks"

    id = db.Column(
        db.Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    recognition_id = db.Column(db.String(255), nullable=False, unique=True)
    title = db.Column(db.String, nullable=False)

    short_description = db.Column(db.Text)
    artist_name = db.Column(db.String)
    artist_bio = db.Column(db.Text)
    story_behind_artwork = db.Column(db.Text)
    inspiration = db.Column(db.Text)
    intended_message = db.Column(db.Text)
    cultural_context = db.Column(db.Text)

    artist_contact = db.Column(JSONB)

    city = db.Column(db.String)
    country = db.Column(db.String)

    latitude = db.Column(db.Numeric(9,6))
    longitude = db.Column(db.Numeric(9,6))

    address = db.Column(db.String)
    created_year = db.Column(db.Integer)

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.func.now()
    )

