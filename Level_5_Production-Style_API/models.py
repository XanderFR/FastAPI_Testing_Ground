# models.py
from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from database import Base

# Each user gets remembered in the database
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password = Column(String)

    # List of posts this user has written
    posts = relationship("Post", back_populates="owner")  # This means: "A user has a list of posts."
    # One User has many arrows pointing to -> Many Posts

# Each blog post gets remembered in the database
class Post(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    content = Column(Text)
    owner_id = Column(Integer, ForeignKey("users.id"))  # This means: "This post belongs to a user."

    # Link the post back to the user who created it
    owner = relationship("User", back_populates="posts")  # A post knows who wrote it.
    # Many unrelated Posts each have one arrow pointing to -> One User