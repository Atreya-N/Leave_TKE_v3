
from datetime import date

from app.database import db
from app.models import LeaveRequest


def validate_leave_dates(start_date, end_date):
    """Validate leave dates and return date objects."""

    try:
        if isinstance(start_date, str):
            start_date = date.fromisoformat(start_date)

        if isinstance(end_date, str):
            end_date = date.fromisoformat(end_date)

    except (TypeError, ValueError):
        raise ValueError("Invalid date format!")

    if end_date < start_date:
        raise ValueError("End date cannot be before start date!")

    return start_date, end_date


def create_leave(employee_id, leave_type, start_date, end_date, reason):
    """Validate and create a leave application."""

    if not all([employee_id, leave_type, start_date, end_date, reason]):
        raise ValueError("All fields are required!")

    if employee_id <= 0:
        raise ValueError("Employee ID must be positive!")

    start_date, end_date = validate_leave_dates(
        start_date,
        end_date
    )

    new_leave = LeaveRequest(
        employee_id=employee_id,
        leave_type=leave_type,
        start_date=start_date,
        end_date=end_date,
        reason=reason
    )

    db.session.add(new_leave)
    db.session.commit()

    return new_leave


def get_leave_by_id(leave_id):
    return db.session.get(LeaveRequest, leave_id)


def get_employee_leaves(employee_id):
    return (
        LeaveRequest.query
        .filter_by(employee_id=employee_id)
        .order_by(LeaveRequest.id.desc())
        .all()
    )


def get_leaves_by_employees(employee_ids):
    if not employee_ids:
        return []

    return (
        LeaveRequest.query
        .filter(LeaveRequest.employee_id.in_(employee_ids))
        .order_by(LeaveRequest.id.desc())
        .all()
    )


def get_all_leaves():
    return LeaveRequest.query.order_by(
        LeaveRequest.id.desc()
    ).all()


def update_employee_leave(
    leave_id,
    employee_id,
    leave_type,
    start_date,
    end_date,
    reason
):
    """Update an employee's own pending leave application."""

    leave = get_leave_by_id(leave_id)

    if leave is None or leave.employee_id != employee_id:
        raise ValueError("Leave application not found!")

    if leave.status != "Pending":
        raise ValueError("Only pending leave applications can be edited!")

    if not all([leave_type, start_date, end_date, reason]):
        raise ValueError("All fields are required!")

    start_date, end_date = validate_leave_dates(
        start_date,
        end_date
    )

    leave.leave_type = leave_type
    leave.start_date = start_date
    leave.end_date = end_date
    leave.reason = reason

    db.session.commit()

    return leave


def delete_employee_leave(leave_id, employee_id):
    """Delete an employee's own pending leave application."""

    leave = get_leave_by_id(leave_id)

    if leave is None or leave.employee_id != employee_id:
        raise ValueError("Leave application not found!")

    if leave.status != "Pending":
        raise ValueError("Only pending leave applications can be deleted!")

    db.session.delete(leave)
    db.session.commit()


def update_leave_decision(leave_id, status, manager_remarks):
    """Update a leave application's decision."""

    leave = get_leave_by_id(leave_id)

    if leave is None:
        raise ValueError("Leave application not found!")

    if status not in ["Approved", "Rejected"]:
        raise ValueError("Invalid leave status!")

    leave.status = status
    leave.manager_remarks = manager_remarks

    db.session.commit()

    return leave
