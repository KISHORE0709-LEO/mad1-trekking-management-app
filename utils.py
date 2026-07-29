from functools import wraps
from flask import redirect, url_for, flash, request
from flask_login import current_user

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Check if user is logged in and is an admin
        if not current_user.is_authenticated or current_user.role != 'admin':
            flash('You do not have permission to access the admin panel.', 'error')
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
        
        # Ensure staff is approved before accessing anything except the pending page
        if current_user.staff_profile.approval_status != 'approved':
            if request.endpoint != 'staff.pending':
                flash('Your account is pending admin approval.', 'warning')
                return redirect(url_for('staff.pending'))
                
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
