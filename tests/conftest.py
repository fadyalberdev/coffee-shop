import os

# Must be set before app.py is imported: Flask-SQLAlchemy creates its engine at import time.
os.environ["DATABASE_URL"] = "sqlite:///:memory:"
