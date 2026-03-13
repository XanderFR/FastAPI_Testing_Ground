# FastAPI_Testing_Ground

A collection of five Python projects designed to take a learner from **absolute beginner to intermediate/resume-ready** skills in backend API development using **FastAPI**. Each project introduces progressively more advanced concepts, including CRUD operations, data validation, database integration, authentication, and token-based authorization.

**Original idea and design:** Alexander Dave Flores Respicio  
**Code assistance:** ChatGPT

---

## Key Features

### **Level 1 — Simple To-Do API**

Introduces the fundamentals of FastAPI by creating a basic in-memory task manager.  
Learners implement endpoints to create, read, update, and delete tasks while understanding how FastAPI routes work.

Concepts covered:

* FastAPI routing (`GET`, `POST`, `PUT`, `DELETE`)
* Request and response handling
* Basic Python data storage (lists/dictionaries)
* Interactive API documentation using Swagger UI

---

### **Level 2 — Notes API with Pydantic Validation**

Builds a simple Notes API while introducing **Pydantic schemas** for structured request validation.  
This level demonstrates how FastAPI ensures incoming data follows a defined structure.

Concepts covered:

* Pydantic models for request validation
* Structured request and response bodies
* Data validation and automatic error responses
* Improved API structure

---

### **Level 3 — Blog API with Database Persistence**

Introduces **database integration** using SQLAlchemy and SQLite.  
Instead of storing data in memory, blog posts are now persisted in a real database.

Concepts covered:

* SQLAlchemy ORM models
* SQLite database setup
* Database sessions and dependency injection
* Data persistence across server restarts

---

### **Level 4 — Notes API with User Accounts**

Adds **user management and password security** to the API.  
Users can register and create personal notes that are stored in the database.

Concepts covered:

* User registration
* Password hashing with PBKDF2
* Database relationships (users → notes)
* Modular FastAPI project structure

---

### **Level 5 — Authenticated Blog API with JWT**

Implements **token-based authentication** using JSON Web Tokens (JWT).  
Users log in to receive an access token and can create blog posts associated with their account.

Concepts covered:

* JWT authentication
* OAuth2 password flow
* Protected API routes
* Authorization for user-owned resources

---

## Supporting Python Modules

* `main.py` — Entry point for the FastAPI application and API route definitions.
* `models.py` — SQLAlchemy database models defining tables such as Users, Notes, and Posts.
* `schemas.py` — Pydantic schemas used for request validation and response formatting.
* `database.py` — Database connection setup and session management.
* `auth.py` — Password hashing utilities and JWT token generation/verification.
* `deps.py` — Dependency helpers such as retrieving the current authenticated user.

---

## Technologies Used

* **FastAPI**
* **Pydantic**
* **SQLAlchemy**
* **SQLite**
* **JWT Authentication**
* **Uvicorn**

---

## Purpose & Impact

This project series demonstrates a **progressive learning path in backend API development**. By completing these projects, a learner gains:

* Practical experience building RESTful APIs with FastAPI.
* Understanding of request validation and API schema design.
* Hands-on database integration using SQLAlchemy.
* Experience implementing authentication and authorization systems.
* Confidence building backend services with a professional project structure.

Together, these projects represent **resume-ready backend development experience** and provide a strong foundation for more advanced topics such as asynchronous APIs, containerization, deployment, and scalable backend architecture.