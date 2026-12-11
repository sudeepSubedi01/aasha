import uuid

from app.extensions import db

class MediaAsset(db.Model):
    __tablename__ = "media_asset"

    __table_args__ = (
        db.CheckConstraint(
            "(heritage_site_id IS NOT NULL AND street_artwork_id IS NULL) "
            "OR (heritage_site_id IS NULL AND street_artwork_id IS NOT NULL)",
            name="check_media_asset_parent"
        ),
    )


    id = db.Column(
        db.Uuid,
        primary_key=True,
        default=uuid.uuid4,
        nullable=False
    )

    heritage_site_id = db.Column(
        db.Uuid,
        db.ForeignKey(
            "heritage_sites.id",
            ondelete="CASCADE"
        )
    )

    street_artwork_id = db.Column(
        db.Uuid,
        db.ForeignKey(
            "street_artworks.id",
            ondelete="CASCADE"
        )
    )

    media_type = db.Column(db.String, nullable=False)
    media_category = db.Column(db.String)

    s3_key = db.Column(db.Text, nullable=False)

    caption = db.Column(db.Text)
    credit = db.Column(db.Text)

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.func.now()
    )