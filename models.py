from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash
from database import db

class User(UserMixin, db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    def set_password(self, password: str) -> None: self.password_hash = generate_password_hash(password)
    def check_password(self, password: str) -> bool: return check_password_hash(self.password_hash, password)

class Faculty(db.Model):
    __tablename__ = "faculty"
    id = db.Column(db.Integer, primary_key=True); faculty_name = db.Column(db.String, nullable=False)
    employee_id = db.Column(db.String); department = db.Column(db.String); designation = db.Column(db.String)
    mobile = db.Column(db.String); email = db.Column(db.String); status = db.Column(db.String, default="Active")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Student(db.Model):
    __tablename__ = "students"
    id = db.Column(db.Integer, primary_key=True); roll_number = db.Column(db.String)
    student_name = db.Column(db.String); semester = db.Column(db.String); section = db.Column(db.String)
    department = db.Column(db.String); mobile = db.Column(db.String); email = db.Column(db.String)
    status = db.Column(db.String, default="Active"); created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Subject(db.Model):
    __tablename__ = "subjects"
    id = db.Column(db.Integer, primary_key=True); subject_name = db.Column(db.String, nullable=False)
    subject_code = db.Column(db.String); semester = db.Column(db.String); department = db.Column(db.String)
    credits = db.Column(db.Integer); status = db.Column(db.String, default="Active")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class FeedbackRecord(db.Model):
    __tablename__ = "feedback_records"
    id = db.Column(db.Integer, primary_key=True); faculty = db.Column(db.String); subject = db.Column(db.String)
    department = db.Column(db.String); semester = db.Column(db.String); section = db.Column(db.String)
    session = db.Column(db.String); excel_file = db.Column(db.String); generated_on = db.Column(db.DateTime, default=datetime.utcnow)

class ImportRecord(db.Model):
    __tablename__ = "import_records"
    id = db.Column(db.Integer, primary_key=True); filename = db.Column(db.String, nullable=False)
    row_count = db.Column(db.Integer, default=0); imported_at = db.Column(db.DateTime, default=datetime.utcnow)
