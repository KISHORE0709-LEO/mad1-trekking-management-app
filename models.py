from extensions import db
from flask_login import UserMixin
from datetime import datetime

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    
    # Unique identifier for the user
    id = db.Column(db.Integer, primary_key=True)
    # Full name of the user
    name = db.Column(db.String(100), nullable=False)
    # Email address (must be unique)
    email = db.Column(db.String(120), unique=True, nullable=False)
    # Hashed password for authentication
    password_hash = db.Column(db.String(255), nullable=False)
    # Role of the user: 'admin', 'staff', or 'trekker'
    role = db.Column(db.String(20), nullable=False, default='trekker')
    # Account status: active (True) or blacklisted (False)
    is_active = db.Column(db.Boolean, default=True)
    
    # Relationships
    staff_profile = db.relationship('StaffProfile', backref='user', uselist=False)
    bookings = db.relationship('Booking', backref='user', lazy=True)

class StaffProfile(db.Model):
    __tablename__ = 'staff_profiles'
    
    # Unique profile ID
    id = db.Column(db.Integer, primary_key=True)
    # Foreign key referencing the associated User
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    # Contact information
    contact = db.Column(db.String(50), nullable=True)
    # Approval status: 'pending', 'approved', or 'blacklisted'
    approval_status = db.Column(db.String(20), default='pending')

class Trek(db.Model):
    __tablename__ = 'treks'
    
    # Unique Trek ID
    id = db.Column(db.Integer, primary_key=True)
    # Name of the trek
    name = db.Column(db.String(150), nullable=False)
    # Location of the trek
    location = db.Column(db.String(150), nullable=False)
    # Difficulty level (e.g., Easy, Moderate, Hard)
    difficulty = db.Column(db.String(50), nullable=False)
    # Duration in days
    duration_days = db.Column(db.Integer, nullable=False)
    # Number of available slots for booking
    available_slots = db.Column(db.Integer, nullable=False)
    # Foreign key referencing assigned staff (nullable)
    assigned_staff_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    # Status: 'pending', 'approved', 'open', 'closed', 'completed'
    status = db.Column(db.String(20), default='pending')
    # Trek start date
    start_date = db.Column(db.Date, nullable=False)
    # Trek end date
    end_date = db.Column(db.Date, nullable=False)
    
    # Relationships
    bookings = db.relationship('Booking', backref='trek', lazy=True)
    assigned_staff = db.relationship('User', foreign_keys=[assigned_staff_id], backref='assigned_treks')

class Booking(db.Model):
    __tablename__ = 'bookings'
    
    # Unique Booking ID
    id = db.Column(db.Integer, primary_key=True)
    # Foreign key referencing the trekker
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    # Foreign key referencing the booked trek
    trek_id = db.Column(db.Integer, db.ForeignKey('treks.id'), nullable=False)
    # Date and time the booking was made
    booking_date = db.Column(db.DateTime, default=datetime.utcnow)
    # Booking status: 'booked', 'cancelled', or 'completed'
    status = db.Column(db.String(20), default='booked')
