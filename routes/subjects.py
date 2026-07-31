from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required
from database import db
from models import Subject
bp = Blueprint("subjects", __name__, url_prefix="/subjects")
FIELDS = ("subject_name", "subject_code", "semester", "department", "credits")
@bp.route("/", methods=["GET", "POST"])
@login_required
def index():
    if request.method == "POST":
        data={x: request.form.get(x, "").strip() for x in FIELDS}; data["credits"] = int(data["credits"] or 0)
        db.session.add(Subject(**data)); db.session.commit(); flash("Subject saved.", "success"); return redirect(url_for("subjects.index"))
    semester=request.args.get("semester", ""); query=Subject.query
    if semester: query=query.filter_by(semester=semester)
    return render_template("subjects.html", rows=query.order_by(Subject.semester, Subject.subject_name).all(), semesters=[x[0] for x in db.session.query(Subject.semester).distinct() if x[0]], selected=semester, fields=FIELDS)
@bp.post("/<int:item_id>/delete")
@login_required
def delete(item_id): Subject.query.filter_by(id=item_id).delete(); db.session.commit(); flash("Subject removed.", "success"); return redirect(url_for("subjects.index"))
