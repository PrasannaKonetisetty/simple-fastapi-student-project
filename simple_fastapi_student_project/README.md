# Simple Student Management API

A beginner-friendly FastAPI project with basic CRUD operations.

## Install

```bash
pip install fastapi uvicorn
```

## Run

Open a terminal in this project folder and run:

```bash
uvicorn main:app --reload
```

## Test the API

Open http://127.0.0.1:8000/docs

Available endpoints:
- GET `/` - welcome message
- GET `/students` - list all students
- GET `/students/{student_id}` - get one student
- POST `/students` - add a student
- PUT `/students/{student_id}` - update a student
- DELETE `/students/{student_id}` - delete a student

Data is stored in memory, so changes reset when you restart the server.
