# models.py

# Import SQLAlchemy tools
from sqlalchemy import Column, Integer, String, Boolean

# Import the Base class from our database setup
from database import Base


# This class describes a table in our database
# Each attribute becomes a column in the table
class Post(Base):

    # This tells SQLAlchemy the table name
    __tablename__ = "posts"

    # Every post needs a unique ID number
    id = Column(Integer, primary_key=True, index=True)

    # Title of the blog post
    title = Column(String, index=True)

    # Main content of the blog post
    content = Column(String)

    # Is the post published yet?
    published = Column(Boolean, default=True)