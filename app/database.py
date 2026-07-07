from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./jobtracker.db" # tells sql

engine = create_engine( ## Manages the connection to the Database (bridge between pythong and DB)
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker( ## Creates database sessions each request gets own session
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()

from sqlalchemy.orm import Session

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()