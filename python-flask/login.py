from flask import Blueprint, render_template, request, redirect, url_for, session
print("This is __name__ variable ",__name__)
login_bp = Blueprint("login", __name__)

@login_bp.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "1234":
            session["username"] = username
            return redirect(url_for("login.success"))

        
        return "Invalid credentials"
    return render_template("login.html")

@login_bp.route("/success")
def success():
    username = session.get("username")
    return render_template("success.html",username=username)