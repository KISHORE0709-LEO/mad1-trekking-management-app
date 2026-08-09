from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import current_user
from utils import trekker_required
from models import Trek, Booking
from extensions import db

trekker_bp = Blueprint('trekker', __name__, url_prefix='/trekker')

@trekker_bp.route('/dashboard')
@trekker_required
def dashboard():
    # Active bookings (booked)
    active_bookings = Booking.query.filter_by(user_id=current_user.id, status='booked').all()
    return render_template('trekker/dashboard.html', active_bookings=active_bookings)

@trekker_bp.route('/treks')
@trekker_required
def trek_list():
    search = request.args.get('search', '').strip()
    location = request.args.get('location', '').strip()
    difficulty = request.args.get('difficulty', '').strip()
    
    query = Trek.query.filter_by(status='open')
    
    if search:
        query = query.filter(Trek.name.ilike(f'%{search}%') | Trek.location.ilike(f'%{search}%'))
    if location:
        query = query.filter(Trek.location == location)
    if difficulty:
        query = query.filter(Trek.difficulty == difficulty)
        
    treks = query.order_by(Trek.start_date).all()
    
    # Get unique locations for the filter dropdown (only for open treks)
    locations = db.session.query(Trek.location).filter_by(status='open').distinct().all()
    locations = [loc[0] for loc in locations]
    
    return render_template('trekker/trek_list.html', 
                           treks=treks, 
                           search=search, 
                           location_filter=location, 
                           difficulty_filter=difficulty,
                           locations=locations)

@trekker_bp.route('/book/<int:trek_id>', methods=['POST'])
@trekker_required
def book_trek(trek_id):
    # Atomic decrement of available slots to prevent overbooking.
    # We use a database-level UPDATE query that checks conditions simultaneously.
    result = db.session.execute(
        db.update(Trek)
        .where(Trek.id == trek_id, Trek.status == 'open', Trek.available_slots > 0)
        .values(available_slots=Trek.available_slots - 1)
    )
    
    # If no rows were updated, it means either the trek doesn't exist, 
    # it's not open, or available_slots reached 0 precisely when this executed.
    if result.rowcount == 0:
        db.session.rollback()
        flash('Sorry, this trek is either fully booked or no longer open.', 'error')
        return redirect(url_for('trekker.trek_list'))
        
    # If the update succeeded, we can safely create the booking.
    new_booking = Booking(
        user_id=current_user.id,
        trek_id=trek_id,
        status='booked'
    )
    db.session.add(new_booking)
    db.session.commit()
    
    flash('Trek booked successfully!', 'success')
    return redirect(url_for('trekker.dashboard'))

@trekker_bp.route('/cancel_booking/<int:booking_id>', methods=['POST'])
@trekker_required
def cancel_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    
    # Ensure they own the booking
    if booking.user_id != current_user.id:
        flash('You do not have permission to cancel this booking.', 'error')
        return redirect(url_for('trekker.dashboard'))
        
    if booking.status != 'booked':
        flash('This booking cannot be cancelled.', 'error')
        return redirect(url_for('trekker.dashboard'))
        
    # Cancel the booking
    booking.status = 'cancelled'
    
    # Increment the slots back atomically
    db.session.execute(
        db.update(Trek)
        .where(Trek.id == booking.trek_id)
        .values(available_slots=Trek.available_slots + 1)
    )
    
    db.session.commit()
    flash('Booking cancelled successfully.', 'success')
    return redirect(url_for('trekker.dashboard'))

@trekker_bp.route('/history')
@trekker_required
def history():
    # Past/cancelled bookings
    bookings = Booking.query.filter(
        Booking.user_id == current_user.id,
        Booking.status.in_(['cancelled', 'completed'])
    ).order_by(Booking.booking_date.desc()).all()
    
    return render_template('trekker/history.html', bookings=bookings)
