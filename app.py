from flask import Flask, render_template
from flask_login import LoginManager, login_required, current_user
from config import Config
from models import db, User
from auth import auth
import os

app = Flask(__name__)
app.config.from_object(Config)

# ✅ ABSOLUTE PATH
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
INSTANCE_DIR = os.path.join(BASE_DIR, "instance")

# ✅ CREATE instance folder BEFORE db.init_app
os.makedirs(INSTANCE_DIR, exist_ok=True)

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

app.register_blueprint(auth)

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", user=current_user)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()   # ✅ SAFE NOW
    app.run(debug=True)
