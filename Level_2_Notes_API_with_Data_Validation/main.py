# main.py

# Import FastAPI
# This helps us build an API server
from fastapi import FastAPI, HTTPException

# Import the Note blueprint we created
from models import Note


# Create the FastAPI app
# Think of this like turning on our API machine
app = FastAPI()

# FastAPI creates a kind of web application, a multi-form app made from the functions below
# FastAPI takes the functions in the main.py file and makes them forms that process json and other necessary data


# This list will store our notes
# For now it lives only in memory (temporary storage)
notes = []


# -----------------------------
# HOME ROUTE
# -----------------------------

# When someone visits the homepage "/"
@app.get("/")
def home():

    # Send back a welcome message
    return {"message": "Welcome to the Notes API"}


# -----------------------------
# CREATE NOTE
# -----------------------------

# POST means "create something new"
@app.post("/notes")
def create_note(note: Note):

    # Add the new note to our list
    notes.append(note)

    # Return the note so the user can see what was saved
    return {
        "message": "Note created!",
        "note": note
    }


# -----------------------------
# GET ALL NOTES
# -----------------------------

# GET means "give me data"
@app.get("/notes")
def get_notes():

    # Return every note in our list
    return notes


# -----------------------------
# GET ONE NOTE
# -----------------------------

# {note_id} means the user provides a number
# Example: /notes/0
@app.get("/notes/{note_id}")
def get_note(note_id: int):

    # Check if that note exists
    if note_id < len(notes):

        # Return the note
        return notes[note_id]

    # If the note does not exist we send an error
    raise HTTPException(
        status_code=404,
        detail="Note not found"
    )


# -----------------------------
# DELETE NOTE
# -----------------------------

@app.delete("/notes/{note_id}")
def delete_note(note_id: int):

    # Check if note exists
    if note_id < len(notes):

        # Remove the note from the list
        deleted_note = notes.pop(note_id)

        return {
            "message": "Note deleted",
            "note": deleted_note
        }

    # If it doesn't exist we show an error
    raise HTTPException(
        status_code=404,
        detail="Note not found"
    )


# -----------------------------
# SEARCH NOTES
# -----------------------------

# Query parameters let users filter data
# Example: /search?keyword=python
@app.get("/search")
def search_notes(keyword: str):

    # Create an empty list to store results
    results = []

    # Look at every note in our notes list
    for note in notes:

        # If the keyword is inside the title
        if keyword.lower() in note.title.lower():

            # Add that note to the results list
            results.append(note)

    # Return all matching notes
    return results

# Activate with => uvicorn Level_2_Notes_API_with_Data_Validation.main:app --reload
# OR
# "cd Level_2_Notes_API_with_Data_Validation" and then "uvicorn main:app --reload"