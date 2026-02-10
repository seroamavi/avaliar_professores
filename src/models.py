from .extensions import db

class Professor(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    department = db.Column(
        db.String(100)
    )


class Review(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    rating = db.Column(
        db.Integer,
        nullable=False
    )

    comment = db.Column(
        db.Text
    )

    professor_id = db.Column(
        db.Integer,
        db.ForeignKey("professor.id"),
        nullable=False
    )