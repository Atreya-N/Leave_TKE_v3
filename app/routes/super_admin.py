from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from app.utils.decorators import login_required, role_required

from app.services.user_service import (
    get_all_users,
    create_user,
    get_all_managers
)

from app.services.leave_service import get_all_leaves


super_admin_bp = Blueprint("super_admin", __name__)


@super_admin_bp.route("/super_admin_dashboard")
@login_required
@role_required("super_admin")
def dashboard():
    """Display all users and leave applications."""

    users = get_all_users()
    leaves = get_all_leaves()
    managers = get_all_managers()

    return render_template(
        "super_admin/super_admin_dashboard.html",
        users=users,
        leaves=leaves,
        managers=managers
    )


@super_admin_bp.route("/create_user", methods=["POST"])
@login_required
@role_required("super_admin")
def create_user_route():
    """Create a new user account."""

    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    role = request.form.get("role", "").strip()
    manager_id = request.form.get("manager_id", "").strip()

    try:
        create_user(
            username=username,
            password=password,
            role=role,
            manager_id=manager_id or None
        )

    except ValueError as error:
        flash(str(error), "error")
        return redirect(url_for("super_admin.dashboard"))

    flash(
        f"{role.replace('_', ' ').title()} account created successfully!",
        "success"
    )

    return redirect(url_for("super_admin.dashboard"))
