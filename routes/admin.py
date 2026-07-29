from flask import Blueprint, render_template, request, redirect, url_for, flash
from utils import admin_required
from models import User, StaffProfile, Trek, Booking
from extensions import db
from datetime import datetime

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/dashboard')
@admin_required
def dashboard():
    total_treks = Trek.query.count()
    total_users = User.query.filter_by(role='trekker').count()
    total_staff = User.query.filter_by(role='staff').count()
    total_bookings = Booking.query.count()
    return render_template('admin/dashboard.html', 
                           total_treks=total_treks, 
                           total_users=total_users, 
                           total_staff=total_staff, 
                           total_bookings=total_bookings)

@admin_bp.route('/manage_treks')
@admin_required
def manage_treks():
    search = request.args.get('search', '')
    query = Trek.query
    if search:
        query = query.filter(Trek.name.ilike(f'%{search}%'))
    treks = query.all()
    return render_template('admin/manage_treks.html', treks=treks, search=search)

@admin_bp.route('/trek/create', methods=['GET', 'POST'])
@admin_required
def create_trek():
    approved_staff = User.query.join(StaffProfile).filter(User.role == 'staff', StaffProfile.approval_status == 'approved').all()
    
    if request.method == 'POST':
        name = request.form.get('name')
        location = request.form.get('location')
        difficulty = request.form.get('difficulty')
        duration_days = int(request.form.get('duration_days', 0))
        available_slots = int(request.form.get('available_slots', 0))
        assigned_staff_id = request.form.get('assigned_staff_id')
        status = request.form.get('status', 'pending')
        
        start_date = datetime.strptime(request.form.get('start_date'), '%Y-%m-%d').date()
        end_date = datetime.strptime(request.form.get('end_date'), '%Y-%m-%d').date()
        
        if assigned_staff_id == '':
            assigned_staff_id = None
        else:
            assigned_staff_id = int(assigned_staff_id)

        new_trek = Trek(
            name=name, location=location, difficulty=difficulty,
            duration_days=duration_days, available_slots=available_slots,
            assigned_staff_id=assigned_staff_id, status=status,
            start_date=start_date, end_date=end_date
        )
        db.session.add(new_trek)
        db.session.commit()
        flash('Trek created successfully.', 'success')
        return redirect(url_for('admin.manage_treks'))

    return render_template('admin/trek_form.html', trek=None, staff_list=approved_staff)

@admin_bp.route('/trek/<int:trek_id>/edit', methods=['GET', 'POST'])
@admin_required
def edit_trek(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    approved_staff = User.query.join(StaffProfile).filter(User.role == 'staff', StaffProfile.approval_status == 'approved').all()
    
    if request.method == 'POST':
        trek.name = request.form.get('name')
        trek.location = request.form.get('location')
        trek.difficulty = request.form.get('difficulty')
        trek.duration_days = int(request.form.get('duration_days', 0))
        trek.available_slots = int(request.form.get('available_slots', 0))
        
        assigned_staff_id = request.form.get('assigned_staff_id')
        if assigned_staff_id == '':
            trek.assigned_staff_id = None
        else:
            trek.assigned_staff_id = int(assigned_staff_id)
            
        trek.status = request.form.get('status')
        trek.start_date = datetime.strptime(request.form.get('start_date'), '%Y-%m-%d').date()
        trek.end_date = datetime.strptime(request.form.get('end_date'), '%Y-%m-%d').date()

        db.session.commit()
        flash('Trek updated successfully.', 'success')
        return redirect(url_for('admin.manage_treks'))

    return render_template('admin/trek_form.html', trek=trek, staff_list=approved_staff)

@admin_bp.route('/trek/<int:trek_id>/delete', methods=['POST'])
@admin_required
def delete_trek(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    Booking.query.filter_by(trek_id=trek.id).delete()
    db.session.delete(trek)
    db.session.commit()
    flash('Trek deleted successfully.', 'success')
    return redirect(url_for('admin.manage_treks'))

@admin_bp.route('/manage_staff')
@admin_required
def manage_staff():
    search = request.args.get('search', '')
    query = User.query.filter_by(role='staff').join(StaffProfile)
    if search:
        query = query.filter(User.name.ilike(f'%{search}%'))
    staff_members = query.all()
    return render_template('admin/manage_staff.html', staff_members=staff_members, search=search)

@admin_bp.route('/staff/<int:user_id>/<action>', methods=['POST'])
@admin_required
def staff_action(user_id, action):
    user = User.query.get_or_404(user_id)
    if user.role != 'staff':
        flash('Invalid user role.', 'error')
        return redirect(url_for('admin.manage_staff'))
    
    if action in ['approved', 'blacklisted', 'pending']:
        user.staff_profile.approval_status = action
        db.session.commit()
        flash(f'Staff status updated to {action}.', 'success')
    else:
        flash('Invalid action.', 'error')
        
    return redirect(url_for('admin.manage_staff'))

@admin_bp.route('/manage_users')
@admin_required
def manage_users():
    search = request.args.get('search', '')
    query = User.query.filter_by(role='trekker')
    if search:
        query = query.filter(User.name.ilike(f'%{search}%'))
    users = query.all()
    return render_template('admin/manage_users.html', users=users, search=search)

@admin_bp.route('/user/<int:user_id>/toggle_active', methods=['POST'])
@admin_required
def toggle_user_active(user_id):
    user = User.query.get_or_404(user_id)
    if user.role != 'trekker':
        flash('Cannot modify this user from the trekkers panel.', 'error')
        return redirect(url_for('admin.manage_users'))
    
    user.is_active = not user.is_active
    db.session.commit()
    status = 'activated' if user.is_active else 'blacklisted'
    flash(f'User has been {status}.', 'success')
    return redirect(url_for('admin.manage_users'))

@admin_bp.route('/manage_bookings')
@admin_required
def manage_bookings():
    bookings = Booking.query.order_by(Booking.booking_date.desc()).all()
    return render_template('admin/manage_bookings.html', bookings=bookings)
