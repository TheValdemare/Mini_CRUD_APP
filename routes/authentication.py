from flask import render_template, request, Blueprint, redirect, url_for
from sqlalchemy import or_
from werkzeug.security import generate_password_hash, check_password_hash
from extensions.db import db
from models.users import User

login_user = Blueprint("login_user", __name__)

@login_user.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        login_input = request.form.get("Login")
        password = request.form.get("Password")

        if_user = User.query.filter(or_(User.nickname==login_input, User.email==login_input)).first()
        if if_user and check_password_hash(if_user.password_hash, password):
            return redirect(url_for("login_user.info", nickname=if_user.nickname))
        else:
            error = "Incorrect login or password"

    return render_template("login.html", error=error)

@login_user.route("/info/<nickname>")
def info(nickname):
    if_user = User.query.filter_by(nickname=nickname).first()
    if if_user:
        return render_template("info.html", user=if_user)
    else:
        return redirect(url_for("login.user.login"))
