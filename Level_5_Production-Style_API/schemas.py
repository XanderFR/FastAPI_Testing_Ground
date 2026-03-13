# schemas.py
from pydantic import BaseModel

# Data we get when registering a user
class UserCreate(BaseModel):
    username: str
    password: str

# Data we send back about a user (no password!)
class UserOut(BaseModel):
    id: int
    username: str

    class Config:
        orm_mode = True

# Data we get when creating or updating a post
class PostCreate(BaseModel):
    title: str
    content: str

# Data we send back about a post
class PostOut(BaseModel):
    id: int
    title: str
    content: str
    owner_id: int

    class Config:
        orm_mode = True