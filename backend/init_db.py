from app.db.base import Base
from app.db.session import engine
from app.models import User, MoodLog

def init_db():
    print("Creating tables...")
    Base.metadata.create_all(bind=engine)
    print("Tables created.")

if __name__ == "__main__":
    init_db()
