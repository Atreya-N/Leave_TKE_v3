import os

from flask import Flask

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

    # Ensure the instance directory exists
    os.makedirs(app.instance_path, exist_ok=True)

    # Initialize SQLAlchemy
    db.init_app(app)

    # Import models so SQLAlchemy knows about all database tables
    from app.models import User, LeaveRequest

    # Create missing database tables
    with app.app_context():
        db.create_all()

    return app
