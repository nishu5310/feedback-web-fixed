"""Feedback Automation web application factory."""
from pathlib import Path
from flask import Flask
from flask_login import LoginManager
from flask_wtf.csrf import CSRFProtect
from config import BACKUP_DIR, Config, LOG_DIR, OUTPUT_DIR, UPLOAD_DIR
from database import db
from models import User

login_manager=LoginManager(); login_manager.login_view="auth.login"; login_manager.login_message="Please sign in to continue."
@login_manager.user_loader
def load_user(user_id): return db.session.get(User, int(user_id))
def create_app():
    app=Flask(__name__); app.config.from_object(Config)
    app.config.update(UPLOAD_FOLDER=str(UPLOAD_DIR), OUTPUT_FOLDER=str(OUTPUT_DIR))
    for folder in (UPLOAD_DIR, OUTPUT_DIR, BACKUP_DIR, LOG_DIR): Path(folder).mkdir(parents=True, exist_ok=True)
    db.init_app(app); login_manager.init_app(app); CSRFProtect(app)
    from routes import auth, dashboard, faculty, feedback, reports, settings, students, subjects
    for route in (auth.bp, dashboard.bp, students.bp, faculty.bp, subjects.bp, feedback.bp, reports.bp, settings.bp): app.register_blueprint(route)
    with app.app_context():
        db.create_all()
        if not User.query.filter_by(username="admin").first():
            admin=User(username="admin"); admin.set_password("admin123"); db.session.add(admin); db.session.commit()
    return app
