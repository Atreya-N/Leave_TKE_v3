from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session
)

from app.services.auth_service import authenticate_user


auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/", methods=["GET", "POST"])
def login():
    """Handle user login and redirect according to their role."""

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        user = authenticate_user(username, password)

        if user:

            session["user_id"] = user.id
            session["username"] = user.username
            session["role"] = user.role

            # Redirect users according to their role
            if user.role == "super_admin":
                return redirect(url_for("super_admin.dashboard"))

            elif user.role == "admin":
                return redirect(url_for("admin.dashboard"))

            elif user.role == "manager":
                return redirect(url_for("manager.dashboard"))

            elif user.role == "employee":
                return redirect(url_for("employee.dashboard"))

            else:
                session.clear()
                return "Invalid user role", 403

        return "Invalid username or password"

    return render_template("auth/login.html")

@auth_bp.route("/logout")
def logout():
    """Log out the current user and clear their session."""

    session.clear()

    return redirect(url_for("auth.login"))
