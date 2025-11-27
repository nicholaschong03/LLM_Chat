from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .models import Base

DATABASE_URL = "sqlite:///chat.db"

# For SQLite, check_same_thread=False is needed when using it with FastAPI/threads
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db() -> None:
    """Create all tables in the database"""
    Base.metadata.create_all(bind=engine)

def get_db():
    """Yield a database session for a request and ensure it's closed after use"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()