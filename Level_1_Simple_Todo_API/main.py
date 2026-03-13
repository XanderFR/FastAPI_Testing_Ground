# Import FastAPI framework
# FastAPI helps us build web APIs easily
from fastapi import FastAPI

# Import BaseModel from Pydantic
# Pydantic helps us define what our data should look like
from pydantic import BaseModel


# Create our FastAPI application
# Think of this like starting a small web server
app = FastAPI()

# FastAPI creates a kind of web application, a multi-form app made from the functions below
# FastAPI takes the functions in the main.py file and makes them forms that process json and other necessary data


# Create a class that describes what a Todo looks like
# BaseModel makes sure the data follows this structure
class Todo(BaseModel):
    title: str       # the name of the task
    completed: bool  # whether the task is finished or not


# This will store our todos
# For now we just keep them in a list in memory
# Later projects will use a real database
todos = []


# -----------------------------
# ROOT ENDPOINT
# -----------------------------

# This function runs when someone visits "/"
@app.get("/")
def home():
    # Return a simple message
    return {"message": "Welcome to the Todo API!"}


# -----------------------------
# GET ALL TODOS
# -----------------------------

# When someone sends a GET request to /todos
# this function runs
@app.get("/todos")
def get_todos():
    # Return the list of todos
    return todos


# -----------------------------
# CREATE A TODO
# -----------------------------

# POST means "create something"
# "/todos" = app portion name
# create_todo = app portion purpose
# (todo: Todo) = app portion form for inserting json data
@app.post("/todos")
def create_todo(todo: Todo):
    # Add the new todo to our list
    todos.append(todo)

    # Return a success message
    return {
        "message": "Todo added successfully",
        "todo": todo
    }


# -----------------------------
# UPDATE A TODO
# -----------------------------

# {todo_id} means the user will give us a number
# Example: /todos/0
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: Todo):

    # Check if the id exists
    if todo_id < len(todos):

        # Replace the old todo with the new one
        todos[todo_id] = updated_todo

        return {"message": "Todo updated"}

    # If the id does not exist
    return {"error": "Todo not found"}


# -----------------------------
# DELETE A TODO
# -----------------------------

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):

    # Check if the id exists
    if todo_id < len(todos):

        # Remove the todo from the list
        deleted = todos.pop(todo_id)

        return {
            "message": "Todo deleted",
            "todo": deleted
        }

    return {"error": "Todo not found"}

# Activate with => uvicorn Level_1_Simple_Todo_API.main:app --reload
# OR
# "cd Level_1_Simple_Todo_API" and then "uvicorn main:app --reload"