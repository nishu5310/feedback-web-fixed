from pathlib import Path
from uuid import uuid4
from flask import Blueprint, current_app, flash, redirect, render_template, request, send_from_directory, url_for
from flask_login import login_required
from werkzeug.utils import secure_filename
from database import db
from models import FeedbackRecord, ImportRecord, Student
from services.feedback_engine import FeedbackEngine
from services.reader import ExcelReader
from logger import exception, info

bp = Blueprint("feedback", __name__, url_prefix="/feedback")
ALLOWED = {"xlsx", "xlsm"}
def allowed(name): return "." in name and name.rsplit(".", 1)[1].lower() in ALLOWED
@bp.route("/import", methods=["GET", "POST"])
@login_required
def import_excel():
    if request.method == "POST":
        file = request.files.get("file")
        if not file or not file.filename or not allowed(file.filename): flash("Upload an .xlsx or .xlsm workbook.", "danger"); return redirect(request.url)
        filename = f"{uuid4().hex}_{secure_filename(file.filename)}"; path = Path(current_app.config["UPLOAD_FOLDER"]) / filename; file.save(path)
        reader = ExcelReader(); reader.open(path)
        try: rows=sum(len(data) for data in reader.read_all().values())
        finally: reader.close()
        db.session.add(ImportRecord(filename=filename, row_count=rows)); db.session.commit(); flash("Workbook uploaded and validated.", "success")
        return redirect(url_for("feedback.generate", filename=filename))
    return render_template("import_excel.html")
@bp.route("/generate", methods=["GET", "POST"])
@login_required
def generate():
    filename=request.values.get("filename", ""); outputs=[]
    if request.method == "POST":
        filename = Path(filename).name
        source=Path(current_app.config["UPLOAD_FOLDER"]) / filename
        if not source.is_file(): flash("Select an uploaded workbook first.", "danger"); return redirect(url_for("feedback.import_excel"))
        output=f"feedback_{uuid4().hex}_{source.name}"
        try:
            info("Generate endpoint received uploaded workbook: %s", source)
            meta=FeedbackEngine().generate(source, Path(current_app.config["OUTPUT_FOLDER"]) / output)
            db.session.add(FeedbackRecord(excel_file=output)); db.session.commit()
            flash("Feedback workbook generated successfully. You can download it below.", "success")
            outputs=[(output, meta)]
        except Exception:
            db.session.rollback()
            exception("Generate endpoint failed for workbook: %s", source)
            flash("Feedback generation could not be completed. Check the server console for details and try a valid Excel workbook.", "danger")
    return render_template("feedback.html", filename=filename, outputs=outputs)
@bp.get("/downloads/<path:filename>")
@login_required
def download(filename): return send_from_directory(current_app.config["OUTPUT_FOLDER"], filename, as_attachment=True)
@bp.get("/export/students")
@login_required
def export_students():
    import csv
    from io import StringIO
    from flask import Response
    buffer=StringIO(); writer=csv.writer(buffer); writer.writerow(["Roll number", "Name", "Semester", "Section", "Department", "Mobile", "Email"])
    for item in Student.query.order_by(Student.roll_number): writer.writerow([item.roll_number, item.student_name, item.semester, item.section, item.department, item.mobile, item.email])
    return Response(buffer.getvalue(), mimetype="text/csv", headers={"Content-Disposition":"attachment; filename=students.csv"})
