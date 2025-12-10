import os
from dotenv import load_dotenv
load_dotenv()

from app.db import SessionLocal, Base, engine
from app.models import User
from app.auth import hash_password

def run():
    # Ensure tables exist
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        admin = db.query(User).filter_by(email="admin@example.com").first()
        if not admin:
            admin = User(email="admin@example.com", password_hash=hash_password("Admin123!"), role="admin")
            db.add(admin)
        user = db.query(User).filter_by(email="user@example.com").first()
        if not user:
            user = User(email="user@example.com", password_hash=hash_password("User123!"), role="user")
            db.add(user)
        db.commit()
    finally:
        db.close()

if __name__ == "__main__":
    run()
