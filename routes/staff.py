from flask import Blueprint, render_template
from flask_login import login_required

staff_bp = Blueprint('staff', __name__, url_prefix='/staff')

@staff_bp.route('/dashboard')
@login_required
def dashboard():
    return "Staff Dashboard - Under Construction"
