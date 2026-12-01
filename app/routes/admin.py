
from flask import Blueprint, redirect, url_for

from app.utils.decorators import login_required, role_required


admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/admin_dashboard")
@login_required
@role_required("admin")
def dashboard():
    """Redirect Admin users to the shared administration dashboard."""

    return redirect(url_for("super_admin.dashboard"))
