# schemas.py
# Defines Pydantic schemas to validate API input/output

from pydantic import BaseModel

# For creating a user
class UserCreate(BaseModel):
    username: str
    password: str

# For reading user info
class UserRead(BaseModel):
    id: int
    username: str

    class Config:
        orm_mode = True

# For creating a note
class NoteCreate(BaseModel):
    title: str
    content: str

# For reading a note
class NoteRead(BaseModel):
    id: int
    title: str
    content: str
    owner_id: int

    class Config:
        orm_mode = True