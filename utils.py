from functools import wraps
from flask import redirect, url_for, flash
from flask_login import current_user

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Check if user is logged in and is an admin
        if not current_user.is_authenticated or current_user.role != 'admin':
            flash('You do not have permission to access the admin panel.', 'error')
            # auth.login will automatically redirect logged-in users to their correct dashboard
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

def staff_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Check if user is logged in and is staff
        if not current_user.is_authenticated or current_user.role != 'staff':
            flash('You do not have permission to access the staff panel.', 'error')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function

def trekker_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Check if user is logged in and is a trekker
        if not current_user.is_authenticated or current_user.role != 'trekker':
            flash('You do not have permission to access the trekker panel.', 'error')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function
