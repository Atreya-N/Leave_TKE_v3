
from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session
)

from app.utils.decorators import login_required, role_required

from app.services.leave_service import (
    create_leave,
    get_leave_by_id,
    get_employee_leaves,
    update_employee_leave,
    delete_employee_leave
)


employee_bp = Blueprint("employee", __name__)


@employee_bp.route("/dashboard")
@login_required
@role_required("employee")
def dashboard():
    """Display the employee's leave applications."""

    employee_id = session["user_id"]

    leaves = get_employee_leaves(employee_id)

    return render_template(
        "employee/dashboard.html",
        leaves=leaves
    )


@employee_bp.route("/apply", methods=["GET", "POST"])
@login_required
@role_required("employee", "manager")
def apply_leave():
    """Allow employees and managers to apply for leave."""

    if request.method == "POST":

        employee_id = session["user_id"]
        leave_type = request.form.get("leave_type")
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")
        reason = request.form.get("reason")

        try:
            create_leave(
                employee_id,
                leave_type,
                start_date,
                end_date,
                reason
            )

        except ValueError as error:
            return str(error), 400

        if session["role"] == "manager":
            return redirect(url_for("manager.dashboard"))

        return redirect(url_for("employee.dashboard"))

    return render_template("employee/apply_leave.html")


@employee_bp.route("/edit/<int:leave_id>", methods=["GET", "POST"])
@login_required
@role_required("employee", "manager")
def edit_leave(leave_id):
    """Allow users to edit their own pending leave applications."""

    employee_id = session["user_id"]

    leave = get_leave_by_id(leave_id)

    if leave is None or leave.employee_id != employee_id:
        return "Leave application not found!", 404

    if leave.status != "Pending":
        return "Only pending leave applications can be edited!", 403

    if request.method == "POST":

        leave_type = request.form.get("leave_type")
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")
        reason = request.form.get("reason")

        try:
            update_employee_leave(
                leave_id,
                employee_id,
                leave_type,
                start_date,
                end_date,
                reason
            )

        except ValueError as error:
            return str(error), 400

        if session["role"] == "employee":
            return redirect(url_for("employee.dashboard"))

        return redirect(url_for("manager.dashboard"))

    return render_template(
        "employee/edit_leave.html",
        leave=leave
    )


@employee_bp.route("/delete/<int:leave_id>", methods=["POST"])
@login_required
@role_required("employee", "manager")
def delete_leave_record(leave_id):
    """Allow users to delete their own pending leave applications."""

    employee_id = session["user_id"]

    leave = get_leave_by_id(leave_id)

    if leave is None or leave.employee_id != employee_id:
        return "Leave application not found!", 404

    if leave.status != "Pending":
        return "Only pending leave applications can be deleted!", 403

    delete_employee_leave(
        leave_id,
        employee_id
    )

    if session["role"] == "employee":
        return redirect(url_for("employee.dashboard"))

    return redirect(url_for("manager.dashboard"))
