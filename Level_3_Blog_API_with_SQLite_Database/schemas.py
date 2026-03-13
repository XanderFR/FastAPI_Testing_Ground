# schemas.py

# Import BaseModel from Pydantic
from pydantic import BaseModel


# This schema describes the data users send when creating a post
class PostCreate(BaseModel):

    # Title of the blog post
    title: str

    # Content of the post
    content: str

    # Is it published?
    published: bool = True


# This schema describes what our API returns
class Post(PostCreate):

    # Database ID
    id: int

    # This tells Pydantic it can read SQLAlchemy objects
    class Config:
        orm_mode = True