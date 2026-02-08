from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import DATABASE_URL

# Engine = connection to database
engine = create_engine(DATABASE_URL)

# SessionLocal = a “conversation” with the database
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base = blueprint for all tables
Base = declarative_base()
