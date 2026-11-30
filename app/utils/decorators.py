
from functools import wraps

from flask import flash, redirect, session, url_for


def login_required(view):
    """Require the user to be logged in."""

    @wraps(view)
    def wrapped_view(*args, **kwargs):

        if "user_id" not in session:
            flash("Please login to continue", "error")
            return redirect(url_for("auth.login"))

        return view(*args, **kwargs)

    return wrapped_view


def role_required(*required_roles):
    """Require the logged-in user to have one of the specified roles."""

    def decorator(view_function):

        @wraps(view_function)
        def wrapper(*args, **kwargs):

            if "user_id" not in session:
                flash("Please login to continue", "error")
                return redirect(url_for("auth.login"))

            if session.get("role") not in required_roles:
                return "You do not have permission to access this page", 403

            return view_function(*args, **kwargs)

        return wrapper

    return decorator
