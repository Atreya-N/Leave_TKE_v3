from flask import Blueprint, render_template, session

from app.utils.decorators import login_required, role_required

from app.services.user_service import get_users_by_manager
from app.services.leave_service import get_leaves_by_employees


manager_bp = Blueprint("manager", __name__)


@manager_bp.route("/manager_dashboard")
@login_required
@role_required("manager")
def dashboard():
    """Display the manager's assigned employees and their leave requests."""

    manager_id = session["user_id"] 

    # Retrieve employees assigned to this manager
    employees = get_users_by_manager(manager_id)

    # Extract employee IDs for the leave query
    employee_ids = [employee.id for employee in employees]

    # Retrieve leave applications belonging to those employees
    team_leaves = get_leaves_by_employees(employee_ids)

    return render_template(
        "manager/manager_dashboard.html",
        leaves=team_leaves,
        employees=employees
    )
