from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Student Management API")

# Temporary in-memory data (resets when the server restarts)
students = {
    1: {"id": 1, "name": "Ananya", "age": 21, "course": "Python"},
    2: {"id": 2, "name": "Rahul", "age": 22, "course": "FastAPI"}
}

class Student(BaseModel):
    name: str
    age: int
    course: str

@app.get("/")
def home():
    return {"message": "Welcome to the Student Management API"}

@app.get("/students")
def get_students():
    return list(students.values())

@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    return students[student_id]

@app.post("/students")
def add_student(student: Student):
    new_id = max(students.keys(), default=0) + 1
    student_data = {"id": new_id, **student.model_dump()}
    students[new_id] = student_data
    return {"message": "Student added successfully", "student": student_data}

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    student_data = {"id": student_id, **student.model_dump()}
    students[student_id] = student_data
    return {"message": "Student updated successfully", "student": student_data}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    deleted_student = students.pop(student_id)
    return {"message": "Student deleted successfully", "student": deleted_student}
