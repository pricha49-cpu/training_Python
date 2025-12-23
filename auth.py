from flask import Blueprint, render_template, redirect, url_for, request, flash
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required
from models import db, User
 
auth = Blueprint("auth", __name__)
 
@auth.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
 
        user_exists = User.query.filter_by(email=email).first()
        if user_exists:
            flash("User already exists")
            return redirect(url_for("auth.signup"))
 
        new_user = User(
            username=username,
            email=email,
            password=generate_password_hash(password)
        )
 
        db.session.add(new_user)
        db.session.commit()
 
        flash("Account created! Please login.")
        return redirect(url_for("auth.login"))
 
    return render_template("signup.html")
 
 
@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]
 
        user = User.query.filter_by(email=email).first()
 
        if not user or not check_password_hash(user.password, password):
            flash("Invalid credentials")
            return redirect(url_for("auth.login"))
 
        login_user(user)   # creates session
        return redirect(url_for("dashboard"))
 
    return render_template("login.html")
 
 
@auth.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))