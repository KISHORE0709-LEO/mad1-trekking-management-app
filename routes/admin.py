from flask import Blueprint, render_template
from utils import admin_required

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/dashboard')
@admin_required
def dashboard():
    return "Admin Dashboard - Under Construction"
