from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

# Render environment variable, set in Render Dashboard
DATABASE_URL = os.getenv("DATABASE_URL")  # e.g., "postgresql://user:pass@host:5432/dbname"

# SQLAlchemy engine
engine = create_engine(DATABASE_URL, echo=True)  # echo=True optional, debugging ke liye

# Session maker
SessionLocal = sessionmaker(bind=engine)

# Base class for models
Base = declarative_base()

# Only run create_all if running locally (optional)
if os.getenv("RENDER") != "true":
    Base.metadata.create_all(bind=engine)
