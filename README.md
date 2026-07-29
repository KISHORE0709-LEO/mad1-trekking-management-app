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