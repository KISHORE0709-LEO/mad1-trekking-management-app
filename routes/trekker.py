from flask import Blueprint, render_template
from flask_login import login_required

trekker_bp = Blueprint('trekker', __name__, url_prefix='/trekker')

@trekker_bp.route('/dashboard')
@login_required
def dashboard():
    return "Trekker Dashboard - Under Construction"
