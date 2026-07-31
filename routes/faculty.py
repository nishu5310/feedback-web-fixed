from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required
from database import db
from models import Faculty
bp = Blueprint("faculty", __name__, url_prefix="/faculty")
FIELDS = ("faculty_name", "employee_id", "department", "designation", "mobile", "email")
@bp.route("/", methods=["GET", "POST"])
@login_required
def index():
    if request.method == "POST": db.session.add(Faculty(**{x: request.form.get(x, "").strip() for x in FIELDS})); db.session.commit(); flash("Faculty member saved.", "success"); return redirect(url_for("faculty.index"))
    department=request.args.get("department", ""); query=Faculty.query
    if department: query=query.filter_by(department=department)
    return render_template("faculty.html", rows=query.order_by(Faculty.faculty_name).all(), departments=[x[0] for x in db.session.query(Faculty.department).distinct() if x[0]], selected=department, fields=FIELDS)
@bp.post("/<int:item_id>/delete")
@login_required
def delete(item_id): Faculty.query.filter_by(id=item_id).delete(); db.session.commit(); flash("Faculty member removed.", "success"); return redirect(url_for("faculty.index"))
