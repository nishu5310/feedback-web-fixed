from flask import Blueprint, render_template
from flask_login import login_required
from database import db
from models import Faculty, FeedbackRecord, Student
bp=Blueprint("reports", __name__, url_prefix="/reports")
@bp.get("/")
@login_required
def index():
    departments=[(x[0] or "Unassigned", x[1]) for x in db.session.query(Student.department, db.func.count(Student.id)).group_by(Student.department)]
    return render_template("reports.html", departments=departments, feedback=FeedbackRecord.query.order_by(FeedbackRecord.generated_on.desc()).all(), faculty_count=Faculty.query.count())
