from flask import Blueprint, render_template
from utils import staff_required

staff_bp = Blueprint('staff', __name__, url_prefix='/staff')

@staff_bp.route('/dashboard')
@staff_required
def dashboard():
    return "Staff Dashboard - Under Construction"
