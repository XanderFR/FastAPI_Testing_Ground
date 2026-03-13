# main.py
# FastAPI app for notes

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas, auth

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# FastAPI creates a kind of web application, a multi-form app made from the functions below
# FastAPI takes the functions in the main.py file and makes them forms that process json and other necessary data


# Dependency to get database session
def get_db():
    db = SessionLocal() # db doesn't get turned into a form, but it does have to enter the FastAPI functions through ()
    try:
        yield db
    finally:
        db.close()


# -----------------------------
# REGISTER USER
# -----------------------------
@app.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    # Check if username exists
    if db.query(models.User).filter(models.User.username == user.username).first():
        raise HTTPException(status_code=400, detail="Username already exists")

    hashed = auth.hash_password(user.password)
    db_user = models.User(username=user.username, password=hashed)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return {"message": "User registered", "user_id": db_user.id}


# -----------------------------
# LOGIN USER
# -----------------------------
@app.post("/login")
def login(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.username == user.username).first()
    if not db_user or not auth.verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"message": f"Welcome {db_user.username}!"}


# -----------------------------
# CREATE NOTE
# -----------------------------
@app.post("/notes")
def create_note(note: schemas.NoteCreate, db: Session = Depends(get_db)):
    # Assign note to first user (for simplicity)
    owner_id = 1
    db_note = models.Note(title=note.title, content=note.content, owner_id=owner_id)
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return {"message": "Note created", "note_id": db_note.id}


# -----------------------------
# LIST NOTES
# -----------------------------
@app.get("/notes")
def list_notes(db: Session = Depends(get_db)):
    notes = db.query(models.Note).all()
    return notes

# Activate with => "cd Level_4_Simple_Notes_App_with_Authentication_and_Persistent_Storage" and then "uvicorn main:app --reload"