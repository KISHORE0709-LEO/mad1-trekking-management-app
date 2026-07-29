from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import current_user, login_required
from utils import staff_required
from models import Trek, Booking
from extensions import db

staff_bp = Blueprint('staff', __name__, url_prefix='/staff')

@staff_bp.route('/pending')
@login_required
def pending():
    if current_user.role != 'staff':
        return redirect(url_for('auth.login'))
    if current_user.staff_profile.approval_status == 'approved':
        return redirect(url_for('staff.dashboard'))
    return render_template('staff/pending.html')

@staff_bp.route('/dashboard')
@staff_required
def dashboard():
    # Show assigned treks and users registered per trek (bookings)
    assigned_treks = Trek.query.filter_by(assigned_staff_id=current_user.id).all()
    return render_template('staff/dashboard.html', treks=assigned_treks)

@staff_bp.route('/trek/<int:trek_id>/update', methods=['POST'])
@staff_required
def update_trek(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    
    # Verify this staff member is assigned to this trek
    if trek.assigned_staff_id != current_user.id:
        flash('You are not authorized to update this trek.', 'error')
        return redirect(url_for('staff.dashboard'))
        
    new_slots = request.form.get('available_slots')
    new_status = request.form.get('status')
    
    if new_slots is not None:
        trek.available_slots = int(new_slots)
    if new_status:
        trek.status = new_status
        
    db.session.commit()
    flash(f'Trek "{trek.name}" updated successfully.', 'success')
    return redirect(url_for('staff.dashboard'))
