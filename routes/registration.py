from flask import render_template, request, Blueprint
from werkzeug.security import generate_password_hash, check_password_hash
from extensions.db import db
from models.users import User
from sqlalchemy import or_
import re

add_user = Blueprint("add_user", __name__)

@add_user.route("/add", methods=["GET", "POST"])
def add():
    error = None
    success = None

    nickname_error = None
    email_error = None
    password_error = None

    email_pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'


    if request.method == "POST":
        nickname = request.form.get("Nickname")
        email = request.form.get("Email")
        password = request.form.get("Password")

        if len(nickname) <= 0:
            nickname_error = "Nickname is required"

        if not re.match(email_pattern, email):
            email_error = "Email incorrect"

        if len(password) <= 7:
            password_error = "Password must be at least 8 characters"

        if not(nickname_error or email_error or password_error):
            if_user = User.query.filter(or_(User.nickname==nickname, User.email==email)).first()
            if if_user:
                error = "User is already registered"
            else:
                hashed_password = generate_password_hash(password)
                new_user = User(nickname=nickname, email=email, password_hash=hashed_password)
                db.session.add(new_user)
                db.session.commit()
                success = "Registration has been successful"

    return render_template("add.html", error=error,
                           success=success, nickname_error=nickname_error,
                           email_error=email_error, password_error=password_error)