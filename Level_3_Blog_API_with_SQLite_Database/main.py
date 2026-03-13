# main.py

# Import FastAPI
from fastapi import FastAPI, Depends, HTTPException

# Import database session
from sqlalchemy.orm import Session

# Import our files
import models
import schemas
from database import engine, SessionLocal


# This creates the database tables if they do not exist
models.Base.metadata.create_all(bind=engine)


# Create the FastAPI app
app = FastAPI()

# FastAPI creates a kind of web application, a multi-form app made from the functions below
# FastAPI takes the functions in the main.py file and makes them forms that process json and other necessary data


# This function creates a database session
# Think of it like opening a conversation with the database
def get_db():

    db = SessionLocal()  # db doesn't get turned into a form, but it does have to enter the FastAPI functions through ()

    try:
        yield db

    finally:
        # This closes the conversation with the database
        db.close()


# -----------------------------
# CREATE POST
# -----------------------------
@app.post("/posts")
def create_post(post: schemas.PostCreate, db: Session = Depends(get_db)):

    # Convert the request data into a database object
    new_post = models.Post(**post.dict())

    # Add it to the database
    db.add(new_post)

    # Save the changes
    db.commit()

    # Refresh gets the new ID created by the database
    db.refresh(new_post)

    return new_post


# -----------------------------
# GET ALL POSTS
# -----------------------------
@app.get("/posts")
def get_posts(db: Session = Depends(get_db)):

    # Ask the database for all posts
    posts = db.query(models.Post).all()

    return posts


# -----------------------------
# GET ONE POST
# -----------------------------
@app.get("/posts/{post_id}")
def get_post(post_id: int, db: Session = Depends(get_db)):

    # Look for the post with this ID
    post = db.query(models.Post).filter(models.Post.id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    return post


# -----------------------------
# DELETE POST
# -----------------------------
@app.delete("/posts/{post_id}")
def delete_post(post_id: int, db: Session = Depends(get_db)):

    post = db.query(models.Post).filter(models.Post.id == post_id)

    if post.first() is None:
        raise HTTPException(status_code=404, detail="Post not found")

    post.delete()
    db.commit()

    return {"message": "Post deleted"}

# Activate with => "cd Level_3_Blog_API_with_SQLite_Database" and then "uvicorn main:app --reload"