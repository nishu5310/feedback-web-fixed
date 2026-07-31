from flask import Blueprint, render_template
from flask_login import login_required
from models import Faculty, FeedbackRecord, ImportRecord, Student, Subject
bp = Blueprint("dashboard", __name__)
@bp.get("/")
@login_required
def index():
    counts = {"students": Student.query.count(), "faculty": Faculty.query.count(), "subjects": Subject.query.count(), "imports": ImportRecord.query.count(), "feedback": FeedbackRecord.query.count()}
    recent = FeedbackRecord.query.order_by(FeedbackRecord.generated_on.desc()).limit(6).all()
    return render_template("dashboard.html", counts=counts, recent=recent)
