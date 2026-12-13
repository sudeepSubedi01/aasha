from models import db


class HeritageSite(db.Model):
    __tablename__ = "heritage_sites"

    id = db.Column(db.UUID(as_uuid=True), primary_key=True)
    recognition_id = db.Column(db.String(255), unique=True, nullable=False)
    name = db.Column(db.String(255), nullable=False)

    short_description = db.Column(db.Text)
    historical_background = db.Column(db.Text)
    cultural_significance = db.Column(db.Text)
    architectural_overview = db.Column(db.Text)
    visitor_information = db.Column(db.Text)

    city = db.Column(db.String(100))
    country = db.Column(db.String(100))

    latitude = db.Column(db.Numeric(10, 7))
    longitude = db.Column(db.Numeric(10, 7))

    address = db.Column(db.Text)

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False
    )

    def to_dict(self):
        return {
            "id": str(self.id),
            "recognition_id": self.recognition_id,
            "name": self.name,
            "short_description": self.short_description,
            "historical_background": self.historical_background,
            "cultural_significance": self.cultural_significance,
            "architectural_overview": self.architectural_overview,
            "visitor_information": self.visitor_information,
            "city": self.city,
            "country": self.country,
            "latitude": float(self.latitude) if self.latitude is not None else None,
            "longitude": float(self.longitude) if self.longitude is not None else None,
            "address": self.address,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }