from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import User, StaffProfile
from extensions import db

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect_based_on_role(current_user.role)

    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role')

        # Prevent registering as admin
        if role not in ['staff', 'trekker']:
            flash('Invalid role selected.', 'error')
            return redirect(url_for('auth.register'))

        user_exists = User.query.filter_by(email=email).first()
        if user_exists:
            flash('Email already registered.', 'error')
            return redirect(url_for('auth.register'))

        new_user = User(
            name=name,
            email=email,
            password_hash=generate_password_hash(password),
            role=role,
            is_active=True
        )
        db.session.add(new_user)
        db.session.flush() # Flush to assign new_user.id before using it for StaffProfile

        if role == 'staff':
            contact = request.form.get('contact')
            staff_profile = StaffProfile(
                user_id=new_user.id,
                contact=contact,
                approval_status='pending'
            )
            db.session.add(staff_profile)

        db.session.commit()
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('auth/register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect_based_on_role(current_user.role)

    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = User.query.filter_by(email=email).first()

        if not user or not check_password_hash(user.password_hash, password):
            flash('Please check your login details and try again.', 'error')
            return redirect(url_for('auth.login'))

        if not user.is_active:
            flash('Your account is deactivated. Please contact support.', 'error')
            return redirect(url_for('auth.login'))

        login_user(user)
        return redirect_based_on_role(user.role)

    return render_template('auth/login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))

@auth_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        contact = request.form.get('contact', '').strip()
        current_password = request.form.get('current_password', '')
        new_password = request.form.get('new_password', '')

        if not name or not email:
            flash('Name and Email are required fields.', 'error')
            return redirect(url_for('auth.profile'))

        # Check if email is being changed and if it is already taken
        if email != current_user.email:
            existing_user = User.query.filter(User.email == email, User.id != current_user.id).first()
            if existing_user:
                flash('That email address is already in use by another account.', 'error')
                return redirect(url_for('auth.profile'))

        # Handle password change if attempted
        if new_password:
            if not current_password or not check_password_hash(current_user.password_hash, current_password):
                flash('Incorrect current password. Password was not updated.', 'error')
                return redirect(url_for('auth.profile'))
            current_user.password_hash = generate_password_hash(new_password)

        current_user.name = name
        current_user.email = email

        if current_user.role == 'staff' and current_user.staff_profile:
            current_user.staff_profile.contact = contact

        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('auth.profile'))

    return render_template('auth/profile.html')

def redirect_based_on_role(role):
    if role == 'admin':
        return redirect(url_for('admin.dashboard'))
    elif role == 'staff':
        return redirect(url_for('staff.dashboard'))
    else:
        return redirect(url_for('trekker.dashboard'))
