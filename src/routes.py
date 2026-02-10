from flask import Blueprint, render_template, request, redirect
from .extensions import db
from .models import Professor, Review

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():

    professors = Professor.query.all()

    return render_template(
        "index.html",
        professors=professors
    )


@main_bp.route("/professor/<int:id>")
def professor_page(id):

    professor = confirms = Professor.query.get(id)

    reviews = Review.query.filter_by(
        professor_id=id
    ).all()

    return render_template(
        "professor.html",
        professor=professor,
        reviews=reviews
    )


@main_bp.route("/add_professor", methods=["POST"])
def add_professor():

    name = request.form["name"]

    department = request.form["department"]

    professor = Professor(
        name=name,
        department=department
    )

    db.session.add(professor)

    db.session.commit()

    return redirect("/")


@main_bp.route("/add_review/<int:professor_id>", methods=["POST"])
def add_review(professor_id):

    rating = request.form["rating"]

    comment = request.form["comment"]

    review = Review(
        rating=rating,
        comment=comment,
        professor_id=professor_id
    )

    db.session.add(review)

    db.session.commit()

    return redirect(f"/professor/{professor_id}")