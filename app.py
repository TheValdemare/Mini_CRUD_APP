from flask import Flask, render_template
from extensions.db import db
from routes.registration import add_user
from routes.authentication import login_user
from models.users import User

app = Flask(__name__)
app.register_blueprint(add_user, url_prefix="/user")
app.register_blueprint(login_user, url_prefix="/user")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)

@app.route("/")
def main():
    return render_template("index.html")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)

