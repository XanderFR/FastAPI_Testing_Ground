# main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer

import models, schemas, auth, deps
from database import engine

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# Create tables in the database
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# FastAPI creates a kind of web application, a multi-form app made from the functions below
# FastAPI takes the functions in the main.py file and makes them forms that process json and other necessary data

# -----------------------------
# REGISTER USER
# -----------------------------
@app.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(deps.get_db)):
    hashed_password = auth.hash_password(user.password)
    new_user = models.User(username=user.username, password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User registered", "user_id": new_user.id}

# -----------------------------
# LOGIN USER
# -----------------------------
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(deps.get_db)):
    user = db.query(models.User).filter(models.User.username == form_data.username).first()
    if not user or not auth.verify_password(form_data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    access_token = auth.create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

# -----------------------------
# CREATE POST
# -----------------------------
@app.post("/posts")
def create_post(post: schemas.PostCreate, current_user: models.User = Depends(deps.get_current_user), db: Session = Depends(deps.get_db)):
    new_post = models.Post(title=post.title, content=post.content, owner_id=current_user.id)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return {"message": "Post created", "post_id": new_post.id}

# -----------------------------
# GET ALL POSTS
# -----------------------------
@app.get("/posts")
def get_posts(db: Session = Depends(deps.get_db)):
    posts = db.query(models.Post).all()
    return posts

# Activate with => "cd Level_5_Production-Style_API" and then "uvicorn main:app --reload"