Todo List REST API

A complete REST API for managing a Todo List, built with **FastAPI** and **SQLite**.

Features
- Full **CRUD** operations (`GET`, `POST`, `PUT`, `DELETE`)
- Input validation using **Pydantic**
- Local data persistence with **SQLite** (automatic table initialization)
- Protection against **SQL Injection** using parameterized queries (`?`)
- Standard HTTP status code handling (`200`, `201`, `404`)

How To Run
1. Install dependencies:
   pip install fastapi uvicorn
2. Run The Server
   python -m uvicorn main:app --reload
3. Open the interactive documentation (Swagger UI):
   http://127.0.0.1:8000/docs
