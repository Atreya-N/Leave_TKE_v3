
from werkzeug.security import generate_password_hash

from app.database import db
from app.models import User


ALLOWED_ROLES = [
    "employee",
    "manager",
    "admin",
    "super_admin"
]


def get_user_by_username(username):
    return User.query.filter_by(username=username).first()


def get_user_by_id(user_id):
    return db.session.get(User, user_id)


def get_all_users():
    return User.query.order_by(User.id.desc()).all()


def get_users_by_manager(manager_id):
    return User.query.filter_by(manager_id=manager_id).all()


def get_all_managers():
    return User.query.filter_by(role="manager").all()


def create_user(username, password, role, manager_id=None):
    """Validate and create a new user."""

    username = username.strip() if username else ""

    if not username or not password or not role:
        raise ValueError("All required fields must be filled!")

    if role not in ALLOWED_ROLES:
        raise ValueError("Invalid user role selected!")

    if get_user_by_username(username):
        raise ValueError("This username already exists!")

    assigned_manager = None

    if role == "employee" and manager_id:

        try:
            manager_id = int(manager_id)
        except (TypeError, ValueError):
            raise ValueError("Invalid manager selected!")

        assigned_manager = get_user_by_id(manager_id)

        if assigned_manager is None or assigned_manager.role != "manager":
            raise ValueError("Selected manager does not exist!")

    hashed_password = generate_password_hash(password)

    new_user = User(
        username=username,
        password_hash=hashed_password,
        role=role,
        manager_id=assigned_manager.id if assigned_manager else None
    )

    db.session.add(new_user)
    db.session.commit()

    return new_user
