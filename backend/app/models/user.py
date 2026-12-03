import uuid

from app.extensions import db

class User(db.Model):

    __tablename__ = "users"

    id = db.Column(
        db.Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    cognito_sub = db.Column(
        db.String(255),
        nullable=False,
        unique=True
    )

    email = db.Column(
        db.String(255),
        nullable=False,
        unique=True
    )

    preferred_language = db.Column(db.String(5))

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.func.now()
    )

    updated_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        server_default=db.func.now(),
        onupdate=db.func.now()
    )