# models.py
# Defines tables for users and notes

from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password = Column(String)

    # Relationship to notes
    notes = relationship("Note", back_populates="owner")
    # User.notes (example: Alice.notes) ---> list of notes [note1, note2, note3, ...]
    # One to Many, One User can have many notes, Many notes pointing arrows -> to One User

class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(String)
    owner_id = Column(Integer, ForeignKey("users.id"))  # Note.owner_id ---> User.id

    # Connect note to user
    owner = relationship("User", back_populates="notes")
    # Note.owner ("Homework Note.owner") ---> single user "Alice"
    # Many to One, One Note belongs to One User, thus Many notes pointing arrows -> to One User