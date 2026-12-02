
import os

from flask import Flask
from flask_wtf.csrf import CSRFProtect

from config import Config
from app.database import db


def create_app(config_class=Config):
    """Create and configure the Flask application."""

    app = Flask(
        __name__,
        instance_relative_config=True
    )

    # Load application configuration
    app.config.from_object(config_class)

    # Initialize CSRF protection
    csrf = CSRFProtect()
    csrf.init_app(app)

    # Ensure the instance directory exists
    os.makedirs(app.instance_path, exist_ok=True)

    # Initialize SQLAlchemy
    db.init_app(app)

    # Register database models
    from app.models import User, LeaveRequest

    # Import route Blueprints
    from app.routes.auth import auth_bp
    from app.routes.employee import employee_bp
    from app.routes.manager import manager_bp
    from app.routes.admin import admin_bp
    from app.routes.super_admin import super_admin_bp

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(employee_bp)
    app.register_blueprint(manager_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(super_admin_bp)

    # Initialize database tables
    with app.app_context():
        db.create_all()

    return app
