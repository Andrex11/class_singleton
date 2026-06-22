from flask import Flask

from .database import init_db

app = Flask(__name__)
app.config["DATABASE_PATH"] = "app_data.sqlite3"

with app.app_context():
    init_db(app.config["DATABASE_PATH"])

# Importa rutas al final para evitar importaciones circulares.
from . import routes  # noqa: E402,F401
