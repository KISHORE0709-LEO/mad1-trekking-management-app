from app import create_app
from extensions import db
from models import User
from werkzeug.security import generate_password_hash

app = create_app()

def init_database():
    with app.app_context():
        # Create all tables
        db.create_all()
        
        # Check if an admin user already exists
        admin = db.session.execute(db.select(User).filter_by(email='admin@example.com')).scalar_one_or_none()
        if not admin:
            # Seed exactly one admin user with a hashed password
            admin = User(
                name='Administrator',
                email='admin@example.com',
                password_hash=generate_password_hash('admin123'),
                role='admin',
                is_active=True
            )
            db.session.add(admin)
            db.session.commit()
            print("Database initialized and admin user seeded.")
        else:
            print("Database already initialized and admin user exists.")

if __name__ == '__main__':
    init_database()
