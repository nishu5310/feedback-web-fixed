from flask import Blueprint, current_app, render_template
from flask_login import login_required
from services.backup import BackupManager
bp=Blueprint("settings", __name__, url_prefix="/settings")
@bp.get("/")
@login_required
def index(): return render_template("settings.html", upload_limit=current_app.config["MAX_CONTENT_LENGTH"] // 1024 // 1024, backup_dir=BackupManager().backup_root)
