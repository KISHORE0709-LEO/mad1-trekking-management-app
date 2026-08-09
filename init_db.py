from app import create_app
from extensions import db
from models import User, Trek
from werkzeug.security import generate_password_hash
from datetime import date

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

        # Complete list of sample open treks covering Indian states and international countries
        sample_treks = [
            # --- International Destinations ---
            Trek(
                name='Everest Base Camp Trek',
                location='Nepal',
                difficulty='Hard',
                duration_days=14,
                available_slots=10,
                status='open',
                start_date=date(2026, 9, 1),
                end_date=date(2026, 9, 15)
            ),
            Trek(
                name='Annapurna Circuit Trek',
                location='Nepal',
                difficulty='Extreme',
                duration_days=12,
                available_slots=8,
                status='open',
                start_date=date(2026, 9, 20),
                end_date=date(2026, 10, 2)
            ),
            Trek(
                name='Langtang Valley Trek',
                location='Nepal',
                difficulty='Moderate',
                duration_days=8,
                available_slots=12,
                status='open',
                start_date=date(2026, 10, 5),
                end_date=date(2026, 10, 13)
            ),
            Trek(
                name='Inca Trail to Machu Picchu',
                location='Peru',
                difficulty='Hard',
                duration_days=4,
                available_slots=6,
                status='open',
                start_date=date(2026, 9, 15),
                end_date=date(2026, 9, 19)
            ),
            Trek(
                name='Mount Kilimanjaro Trek',
                location='Tanzania',
                difficulty='Extreme',
                duration_days=7,
                available_slots=10,
                status='open',
                start_date=date(2026, 10, 1),
                end_date=date(2026, 10, 8)
            ),
            Trek(
                name='Tour du Mont Blanc',
                location='Switzerland',
                difficulty='Hard',
                duration_days=10,
                available_slots=10,
                status='open',
                start_date=date(2026, 8, 28),
                end_date=date(2026, 9, 7)
            ),
            Trek(
                name='Mount Fuji Ascent Trek',
                location='Japan',
                difficulty='Moderate',
                duration_days=2,
                available_slots=20,
                status='open',
                start_date=date(2026, 9, 2),
                end_date=date(2026, 9, 4)
            ),
            Trek(
                name='Laugavegur Trail Trek',
                location='Iceland',
                difficulty='Moderate',
                duration_days=4,
                available_slots=12,
                status='open',
                start_date=date(2026, 8, 30),
                end_date=date(2026, 9, 3)
            ),
            Trek(
                name='Trolltunga Rock Trek',
                location='Norway',
                difficulty='Hard',
                duration_days=2,
                available_slots=15,
                status='open',
                start_date=date(2026, 9, 10),
                end_date=date(2026, 9, 12)
            ),
            Trek(
                name="Tiger's Nest Monastery Trek",
                location='Bhutan',
                difficulty='Easy',
                duration_days=3,
                available_slots=18,
                status='open',
                start_date=date(2026, 9, 15),
                end_date=date(2026, 9, 18)
            ),
            Trek(
                name='Snowman Trek',
                location='Bhutan',
                difficulty='Extreme',
                duration_days=25,
                available_slots=5,
                status='open',
                start_date=date(2026, 10, 1),
                end_date=date(2026, 10, 26)
            ),
            Trek(
                name='Mount Aconcagua Expedition',
                location='Argentina',
                difficulty='Extreme',
                duration_days=20,
                available_slots=6,
                status='open',
                start_date=date(2026, 11, 10),
                end_date=date(2026, 11, 30)
            ),
            Trek(
                name='Tongariro Alpine Crossing',
                location='New Zealand',
                difficulty='Moderate',
                duration_days=1,
                available_slots=25,
                status='open',
                start_date=date(2026, 11, 5),
                end_date=date(2026, 11, 6)
            ),

            # --- Northern & Himalayan States, India ---
            Trek(
                name='Kedarkantha Winter Trek',
                location='Uttarakhand, India',
                difficulty='Easy',
                duration_days=5,
                available_slots=15,
                status='open',
                start_date=date(2026, 8, 25),
                end_date=date(2026, 8, 30)
            ),
            Trek(
                name='Valley of Flowers Trek',
                location='Uttarakhand, India',
                difficulty='Moderate',
                duration_days=6,
                available_slots=12,
                status='open',
                start_date=date(2026, 9, 5),
                end_date=date(2026, 9, 11)
            ),
            Trek(
                name='Har Ki Dun Valley Trek',
                location='Uttarakhand, India',
                difficulty='Moderate',
                duration_days=7,
                available_slots=14,
                status='open',
                start_date=date(2026, 9, 12),
                end_date=date(2026, 9, 19)
            ),
            Trek(
                name='Roopkund Mystery Lake Trek',
                location='Uttarakhand, India',
                difficulty='Hard',
                duration_days=8,
                available_slots=8,
                status='open',
                start_date=date(2026, 10, 10),
                end_date=date(2026, 10, 18)
            ),
            Trek(
                name='Brahmatal Summit Trek',
                location='Uttarakhand, India',
                difficulty='Moderate',
                duration_days=6,
                available_slots=10,
                status='open',
                start_date=date(2026, 10, 20),
                end_date=date(2026, 10, 26)
            ),
            Trek(
                name='Hampta Pass Trek',
                location='Himachal Pradesh, India',
                difficulty='Moderate',
                duration_days=5,
                available_slots=10,
                status='open',
                start_date=date(2026, 9, 10),
                end_date=date(2026, 9, 15)
            ),
            Trek(
                name='Triund & Snow Line Trek',
                location='Himachal Pradesh, India',
                difficulty='Easy',
                duration_days=3,
                available_slots=20,
                status='open',
                start_date=date(2026, 8, 28),
                end_date=date(2026, 8, 31)
            ),
            Trek(
                name='Pin Parvati Pass Trek',
                location='Himachal Pradesh, India',
                difficulty='Extreme',
                duration_days=11,
                available_slots=6,
                status='open',
                start_date=date(2026, 9, 15),
                end_date=date(2026, 9, 26)
            ),
            Trek(
                name='Kashmir Great Lakes Trek',
                location='Jammu & Kashmir, India',
                difficulty='Hard',
                duration_days=7,
                available_slots=12,
                status='open',
                start_date=date(2026, 8, 25),
                end_date=date(2026, 9, 1)
            ),
            Trek(
                name='Tarsar Marsar Alpine Lake Trek',
                location='Jammu & Kashmir, India',
                difficulty='Moderate',
                duration_days=7,
                available_slots=10,
                status='open',
                start_date=date(2026, 9, 8),
                end_date=date(2026, 9, 15)
            ),
            Trek(
                name='Chadar Frozen Zanskar River Trek',
                location='Ladakh, India',
                difficulty='Extreme',
                duration_days=9,
                available_slots=8,
                status='open',
                start_date=date(2027, 1, 15),
                end_date=date(2027, 1, 24)
            ),
            Trek(
                name='Markha Valley Trek',
                location='Ladakh, India',
                difficulty='Hard',
                duration_days=8,
                available_slots=10,
                status='open',
                start_date=date(2026, 9, 1),
                end_date=date(2026, 9, 9)
            ),

            # --- North-East States, India ---
            Trek(
                name='Goechala Summit Trek',
                location='Sikkim, India',
                difficulty='Hard',
                duration_days=10,
                available_slots=10,
                status='open',
                start_date=date(2026, 10, 1),
                end_date=date(2026, 10, 11)
            ),
            Trek(
                name='Sandakphu Ridge Trek',
                location='West Bengal, India',
                difficulty='Moderate',
                duration_days=6,
                available_slots=15,
                status='open',
                start_date=date(2026, 10, 15),
                end_date=date(2026, 10, 21)
            ),
            Trek(
                name='Dzukou Valley Trek',
                location='Nagaland, India',
                difficulty='Moderate',
                duration_days=4,
                available_slots=15,
                status='open',
                start_date=date(2026, 9, 20),
                end_date=date(2026, 9, 24)
            ),
            Trek(
                name='Double Decker Root Bridge Trek',
                location='Meghalaya, India',
                difficulty='Easy',
                duration_days=3,
                available_slots=20,
                status='open',
                start_date=date(2026, 9, 5),
                end_date=date(2026, 9, 8)
            ),
            Trek(
                name='Seven Lakes High Alpine Trek',
                location='Arunachal Pradesh, India',
                difficulty='Hard',
                duration_days=9,
                available_slots=8,
                status='open',
                start_date=date(2026, 10, 5),
                end_date=date(2026, 10, 14)
            ),
            Trek(
                name='Shirui Kashong Peak Trek',
                location='Manipur, India',
                difficulty='Easy',
                duration_days=2,
                available_slots=15,
                status='open',
                start_date=date(2026, 9, 12),
                end_date=date(2026, 9, 14)
            ),
            Trek(
                name='Phawngpui Blue Mountain Trek',
                location='Mizoram, India',
                difficulty='Moderate',
                duration_days=3,
                available_slots=12,
                status='open',
                start_date=date(2026, 9, 18),
                end_date=date(2026, 9, 21)
            ),
            Trek(
                name='Jampui Hills Eco Ridge Trek',
                location='Tripura, India',
                difficulty='Easy',
                duration_days=2,
                available_slots=15,
                status='open',
                start_date=date(2026, 9, 22),
                end_date=date(2026, 9, 24)
            ),
            Trek(
                name='Elephant Falls & Mikir Hills Trek',
                location='Assam, India',
                difficulty='Easy',
                duration_days=3,
                available_slots=18,
                status='open',
                start_date=date(2026, 9, 25),
                end_date=date(2026, 9, 28)
            ),

            # --- Southern & Western States, India ---
            Trek(
                name='Chembra Peak & Heart Lake Trek',
                location='Kerala, India',
                difficulty='Easy',
                duration_days=2,
                available_slots=25,
                status='open',
                start_date=date(2026, 9, 1),
                end_date=date(2026, 9, 3)
            ),
            Trek(
                name='Agasthyarkoodam Biosphere Trek',
                location='Kerala, India',
                difficulty='Hard',
                duration_days=4,
                available_slots=10,
                status='open',
                start_date=date(2026, 9, 10),
                end_date=date(2026, 9, 14)
            ),
            Trek(
                name='Kudremukh Peak Trail Trek',
                location='Karnataka, India',
                difficulty='Moderate',
                duration_days=3,
                available_slots=15,
                status='open',
                start_date=date(2026, 8, 26),
                end_date=date(2026, 8, 29)
            ),
            Trek(
                name='Tadiandamol Coorg Peak Trek',
                location='Karnataka, India',
                difficulty='Easy',
                duration_days=2,
                available_slots=20,
                status='open',
                start_date=date(2026, 9, 5),
                end_date=date(2026, 9, 7)
            ),
            Trek(
                name='Netravati Peak Ridge Trek',
                location='Karnataka, India',
                difficulty='Moderate',
                duration_days=2,
                available_slots=15,
                status='open',
                start_date=date(2026, 9, 12),
                end_date=date(2026, 9, 14)
            ),
            Trek(
                name='Kalsubai Highest Peak Trek',
                location='Maharashtra, India',
                difficulty='Moderate',
                duration_days=2,
                available_slots=25,
                status='open',
                start_date=date(2026, 8, 30),
                end_date=date(2026, 9, 1)
            ),
            Trek(
                name='Harishchandragad & Konkan Kada Trek',
                location='Maharashtra, India',
                difficulty='Hard',
                duration_days=3,
                available_slots=15,
                status='open',
                start_date=date(2026, 9, 8),
                end_date=date(2026, 9, 11)
            ),
            Trek(
                name='Rajmachi Fort & Valley Trek',
                location='Maharashtra, India',
                difficulty='Easy',
                duration_days=2,
                available_slots=30,
                status='open',
                start_date=date(2026, 9, 19),
                end_date=date(2026, 9, 21)
            ),
            Trek(
                name='Kolli Hills & Agaya Gangai Trek',
                location='Tamil Nadu, India',
                difficulty='Moderate',
                duration_days=2,
                available_slots=15,
                status='open',
                start_date=date(2026, 9, 4),
                end_date=date(2026, 9, 6)
            ),
            Trek(
                name='Araku Valley & Katiki Waterfalls Trek',
                location='Andhra Pradesh, India',
                difficulty='Easy',
                duration_days=3,
                available_slots=20,
                status='open',
                start_date=date(2026, 9, 11),
                end_date=date(2026, 9, 14)
            ),
            Trek(
                name='Ananthagiri Hills Forest Trek',
                location='Telangana, India',
                difficulty='Easy',
                duration_days=1,
                available_slots=30,
                status='open',
                start_date=date(2026, 8, 29),
                end_date=date(2026, 8, 30)
            ),
            Trek(
                name='Dudhsagar Waterfalls Trail Trek',
                location='Goa, India',
                difficulty='Moderate',
                duration_days=2,
                available_slots=25,
                status='open',
                start_date=date(2026, 9, 15),
                end_date=date(2026, 9, 17)
            ),

            # --- Central, Eastern & Western States, India ---
            Trek(
                name='Deomali Highest Peak Trek',
                location='Odisha, India',
                difficulty='Moderate',
                duration_days=3,
                available_slots=15,
                status='open',
                start_date=date(2026, 9, 10),
                end_date=date(2026, 9, 13)
            ),
            Trek(
                name='Mount Abu Wildlife Sanctuary Trek',
                location='Rajasthan, India',
                difficulty='Easy',
                duration_days=2,
                available_slots=20,
                status='open',
                start_date=date(2026, 9, 18),
                end_date=date(2026, 9, 20)
            ),
            Trek(
                name='Girnar Parvat 10000 Steps Trek',
                location='Gujarat, India',
                difficulty='Hard',
                duration_days=2,
                available_slots=25,
                status='open',
                start_date=date(2026, 9, 22),
                end_date=date(2026, 9, 24)
            ),
            Trek(
                name='Pachmarhi Biosphere Hill Trek',
                location='Madhya Pradesh, India',
                difficulty='Easy',
                duration_days=4,
                available_slots=18,
                status='open',
                start_date=date(2026, 9, 26),
                end_date=date(2026, 9, 30)
            ),
            Trek(
                name='Mainpat Plateau & Tiger Point Trek',
                location='Chhattisgarh, India',
                difficulty='Easy',
                duration_days=3,
                available_slots=20,
                status='open',
                start_date=date(2026, 10, 2),
                end_date=date(2026, 10, 5)
            ),
            Trek(
                name='Parasnath Hill Holy Summit Trek',
                location='Jharkhand, India',
                difficulty='Moderate',
                duration_days=2,
                available_slots=20,
                status='open',
                start_date=date(2026, 10, 8),
                end_date=date(2026, 10, 10)
            )
        ]

        existing_names = {t.name for t in Trek.query.all()}
        new_treks = [t for t in sample_treks if t.name not in existing_names]

        if new_treks:
            db.session.add_all(new_treks)
            db.session.commit()
            print(f"Successfully added {len(new_treks)} new treks to the database.")
        else:
            print("All sample treks are already present in the database.")

if __name__ == '__main__':
    init_database()
