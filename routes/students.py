from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required
from database import db
from models import Student
bp = Blueprint("students", __name__, url_prefix="/students")
FIELDS = ("roll_number", "student_name", "semester", "section", "department", "mobile", "email")
@bp.route("/", methods=["GET", "POST"])
@login_required
def index():
    if request.method == "POST":
        db.session.add(Student(**{x: request.form.get(x, "").strip() for x in FIELDS})); db.session.commit(); flash("Student saved.", "success")
        return redirect(url_for("students.index"))
    term = request.args.get("q", "").strip(); query = Student.query
    if term: query = query.filter((Student.student_name.ilike(f"%{term}%")) | (Student.roll_number.ilike(f"%{term}%")))
    return render_template("students.html", rows=query.order_by(Student.roll_number).all(), term=term, fields=FIELDS)
@bp.post("/<int:item_id>/delete")
@login_required
def delete(item_id):
    Student.query.filter_by(id=item_id).delete(); db.session.commit(); flash("Student removed.", "success"); return redirect(url_for("students.index"))
@bp.post("/bulk-delete")
@login_required
def bulk_delete():
    ids = [int(x) for x in request.form.getlist("ids") if x.isdigit()]
    if ids: Student.query.filter(Student.id.in_(ids)).delete(synchronize_session=False); db.session.commit(); flash(f"Removed {len(ids)} student(s).", "success")
    return redirect(url_for("students.index"))
