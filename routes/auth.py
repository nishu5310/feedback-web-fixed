from urllib.parse import urlparse
from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_user, logout_user
from models import User

bp = Blueprint("auth", __name__)
@bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated: return redirect(url_for("dashboard.index"))
    if request.method == "POST":
        user = User.query.filter_by(username=request.form.get("username", "").strip()).first()
        if user and user.check_password(request.form.get("password", "")):
            login_user(user, remember=bool(request.form.get("remember")))
            target = request.args.get("next")
            return redirect(target if target and urlparse(target).netloc == "" else url_for("dashboard.index"))
        flash("Invalid username or password.", "danger")
    return render_template("login.html")
@bp.post("/logout")
def logout():
    logout_user(); flash("You have been signed out.", "success")
    return redirect(url_for("auth.login"))
