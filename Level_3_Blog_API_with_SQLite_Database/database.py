# database.py

# We import tools from SQLAlchemy
# SQLAlchemy helps Python talk to a database
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


# This is the location of our database
# SQLite saves everything inside a file
DATABASE_URL = "sqlite:///./blog.db"


# The engine is like the "connection machine"
# It knows how to talk to the database
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # Needed for SQLite
)


# SessionLocal is what we use to actually send commands to the database
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Base is the class we use when creating database tables
# Think of it like the "parent blueprint"
Base = declarative_base()