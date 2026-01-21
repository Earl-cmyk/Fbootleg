"""db.py

Database connection helper for the Flask application. Exposes `get_db()`
which returns a `sqlite3.Connection` stored on Flask's `g` object.
"""

import sqlite3
from flask import g
import os

# Use the same database path as the app (respect env var)
DATABASE = os.environ.get("DATABASE_PATH", "feed.db")

def get_db():
    if "db" not in g:
        dir_name = os.path.dirname(DATABASE)
        if dir_name:  # only create folder if a directory exists
            os.makedirs(dir_name, exist_ok=True)
        db = sqlite3.connect(DATABASE, timeout=30, check_same_thread=False)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA journal_mode=WAL;")
        db.execute("PRAGMA synchronous=NORMAL;")
        db.execute("PRAGMA foreign_keys=ON;")
        g.db = db
    return g.db
