# Trekking App

This is a Flask-based trekking application with separate roles for admins, staff, and trekkers.

## Folder Structure

```text
trekking_app/
├── app.py                  # entry point, creates the Flask app
├── config.py                # secret key, DB path
├── extensions.py            # db = SQLAlchemy(), login_manager, etc.
├── models.py                 # User, Trek, Booking, StaffProfile
├── init_db.py                 # creates tables + seeds one admin user
├── requirements.txt
├── database.db                 # auto-created, don't touch manually
├── routes/
│   ├── __init__.py
│   ├── auth.py               # register, login, logout
│   ├── admin.py               # admin dashboard + management
│   ├── staff.py               # staff dashboard
│   └── trekker.py             # trekker dashboard + booking
├── templates/
│   ├── base.html
│   ├── auth/
│   │   ├── login.html
│   │   └── register.html
│   ├── admin/
│   │   ├── dashboard.html
│   │   ├── manage_treks.html
│   │   └── manage_staff.html
│   ├── staff/
│   │   └── dashboard.html
│   └── trekker/
│       ├── dashboard.html
│       ├── trek_list.html
│       └── history.html
└── static/
    └── css/
        └── style.css
```

## Setup Instructions

Follow these steps to set up the project on a new laptop:

1. **Clone/Copy the project folder**: Ensure you have the entire `trekking_app` folder on your machine.
2. **Navigate to the project directory** in your terminal:
   ```bash
   cd path/to/trekking_app
   ```
3. **(Optional but recommended) Create a virtual environment**:
   ```bash
   python -m venv venv
   
   # Activate it on Windows:
   venv\Scripts\activate
   
   # Activate it on Mac/Linux:
   source venv/bin/activate
   ```
4. **Install Dependencies**:
   Install Flask and other required packages using the requirements file.
   ```bash
   pip install -r requirements.txt
   ```
5. **Initialize the Database**:
   This script will create the `database.db` file, set up all tables, and seed the default admin account (Email: `admin@example.com`, Password: `admin123`).
   ```bash
   python init_db.py
   ```
6. **Run the Application**:
   ```bash
   python app.py
   ```
   The app will run in debug mode at `http://127.0.0.1:5000/`.

## What to actually learn, in order

You don't need to learn all of Flask deeply — just these, and you're covered for 90% of viva questions:

1. Python basics you should already have: functions, dicts, lists, classes (for models)

2. Flask routing: @app.route, GET vs POST, request.form

3. Jinja2 templates: {{ }}, {% for %}, {% if %}, {% extends %} (for a shared base layout)

4. SQLAlchemy basics: defining a model class, db.session.add(), .commit(), querying with .filter_by()

5. Sessions/login: how session['user_id'] works, or Flask-Login's current_user

6. Password hashing: werkzeug.security — generate_password_hash / check_password_hash (don't store plain text passwords, that's an easy viva gotcha)
7. Decorators for access control: writing a simple @login_required / @admin_required wrapper

## Troubleshooting

### Red Lines in VS Code (Import Errors)
If you see "red squiggly lines" under your `import` statements in VS Code (e.g., `import flask`), it means the editor's Python extension isn't using the environment where your packages are installed.

**To fix this:**
1. Press `Ctrl + Shift + P` (Windows) or `Cmd + Shift + P` (Mac).
2. Type **Python: Select Interpreter** and hit Enter.
3. Select the Python interpreter that corresponds to your `venv` (it should say `('venv': venv)` or similar) or your global Python if you didn't use a virtual environment. The red lines should disappear shortly after.