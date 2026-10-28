"""
CLI Commands for Flask
"""
from service import app
from service.models import db


@app.cli.command("db-create")
def db_create():
    """Creates the database tables"""
    db.create_all()
    print("Database tables created.")
