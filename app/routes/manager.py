
from flask import (
    Blueprint,
    render_template,
    session,
    request,
    redirect,
    url_for,
    flash
)

from app.utils.decorators import login_required, role_required

from app.services.user_service import get_users_by_manager

from app.services.leave_service import (
    get_leaves_by_employees,
    get_employee_leaves,
    decide_team_leave
)


manager_bp = Blueprint("manager", __name__)


@manager_bp.route("/manager_dashboard")
@login_required
@role_required("manager")
def dashboard():
    """Display the manager's team and their own leave applications."""

    manager_id = session["user_id"]

    # Retrieve employees assigned to this manager
    employees = get_users_by_manager(manager_id)

    # Retrieve leave applications belonging to assigned employees
    employee_ids = [employee.id for employee in employees]
    team_leaves = get_leaves_by_employees(employee_ids)

    # Retrieve leave applications submitted by the manager
    my_leaves = get_employee_leaves(manager_id)

    return render_template(
        "manager/manager_dashboard.html",
        leaves=team_leaves,
        employees=employees,
        my_leaves=my_leaves
    )


@manager_bp.route("/manager/leave/<int:leave_id>/approve", methods=["POST"])
@login_required
@role_required("manager")
def approve_leave(leave_id):
    """Approve a pending leave application."""

    manager_id = session["user_id"]
    manager_remarks = request.form.get("manager_remarks", "")

    try:
        decide_team_leave(
            leave_id=leave_id,
            manager_id=manager_id,
            status="Approved",
            manager_remarks=manager_remarks
        )

        flash("Leave application approved successfully!", "success")

    except ValueError as error:
        flash(str(error), "danger")

    return redirect(url_for("manager.dashboard"))


@manager_bp.route("/manager/leave/<int:leave_id>/reject", methods=["POST"])
@login_required
@role_required("manager")
def reject_leave(leave_id):
    """Reject a pending leave application."""

    manager_id = session["user_id"]
    manager_remarks = request.form.get("manager_remarks", "")

    try:
        decide_team_leave(
            leave_id=leave_id,
            manager_id=manager_id,
            status="Rejected",
            manager_remarks=manager_remarks
        )

        flash("Leave application rejected successfully!", "success")

    except ValueError as error:
        flash(str(error), "danger")

    return redirect(url_for("manager.dashboard"))
