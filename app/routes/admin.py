
from flask import Blueprint, render_template

from app.utils.decorators import login_required, role_required

from app.services.user_service import get_all_users
from app.services.leave_service import get_all_leaves


admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/admin_dashboard")
@login_required
@role_required("admin")
def dashboard():
    """Display all users and leave applications for the admin."""

    users = get_all_users()
    leaves = get_all_leaves()

    return render_template(
        "admin_dashboard.html",
        users=users,
        leaves=leaves
    )
