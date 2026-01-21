redopahiler
===============

A small Flask-based project that demonstrates algorithm visualizations (sorting/searching/graphs) and a simple posts feed.

Purpose
- Provide clear, interactive demonstrations of common algorithms.
- Serve as a lightweight example app with user posts and comments.

Quick start
1. Create and activate a virtual environment:

   - Windows (PowerShell):

       python -m venv .venv
       .\.venv\Scripts\Activate.ps1

2. Install dependencies:

       pip install -r requirements.txt

3. Run the app (Windows example):

       set FLASK_APP=app.py
       set FLASK_ENV=development
       flask run

Files and structure
- `app.py` — Flask app, routes, and primary glue code.
- `Sorting.py`, `Searching.py`, `Graph.py`, `TreeBTBST.py`, `StackQueue.py` — algorithm and data-structure helpers.
- `templates/` — Jinja templates for pages and visualization.
- `static/` — CSS and client-side assets.
- `schema.sql`, `init_database.py` — DB schema and initialization scripts.

Contributing
- Keep documentation concise and consistent.
- Use the same one-line module summary followed by a short description in module docstrings.

License
- This repository does not contain a license file. Add one if you plan to share publicly.
