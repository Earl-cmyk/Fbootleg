"""init_database.py

Script to initialize the SQLite database schema for the project.
Run this directly to create necessary tables and enable WAL mode.
"""

import sqlite3
import os

def init_database():
    # Use the same database path as in db.py
    DATABASE = "database.db"
    
    # Create database directory if it doesn't exist
    dir_name = os.path.dirname(DATABASE)
    if dir_name:  # only create folder if there is a directory
        os.makedirs(dir_name, exist_ok=True)
    
    # Connect to the database
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    # Enable WAL mode for better concurrency
    cur.execute("PRAGMA journal_mode=WAL;")
    cur.execute("PRAGMA foreign_keys=ON;")

    # Create tables if they don't exist
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE,
        password TEXT,
        oauth_provider TEXT,
        oauth_id TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )""")

    cur.execute("""
    CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        title TEXT NOT NULL,
        caption TEXT,
        author TEXT,
        post_type TEXT,
        up INTEGER DEFAULT 0,
        down INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )""")

    cur.execute("""
    CREATE TABLE IF NOT EXISTS comments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        post_id INTEGER NOT NULL,
        user_id INTEGER,
        comment TEXT NOT NULL,
        parent_id INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE,
        FOREIGN KEY (user_id) REFERENCES users(id),
        FOREIGN KEY (parent_id) REFERENCES comments(id) ON DELETE CASCADE
    )""")

    # Commit changes and close connection
    conn.commit()
    
    # Verify tables were created
    tables = cur.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall()
    print("\nTables in the database:")
    for table in tables:
        print(f"- {table['name']}")
    
    conn.close()
    print("\nDatabase initialized successfully!")

if __name__ == "__main__":
    init_database()
