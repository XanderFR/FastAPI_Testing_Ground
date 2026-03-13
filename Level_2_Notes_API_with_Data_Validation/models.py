# models.py

# We import BaseModel from Pydantic
# Pydantic helps us make sure the data people send to our API is correct
from pydantic import BaseModel
from typing import Optional


# This class describes what a Note looks like
# Think of it like a blueprint for building notes
class Note(BaseModel):

    # Every note will have a title
    title: str

    # The content is the main text of the note
    content: str

    # This tells us if the note is important or not
    # Optional means the user does NOT have to send it
    important: Optional[bool] = False