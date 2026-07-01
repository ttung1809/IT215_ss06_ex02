from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]


class StudentCreate(BaseModel):
    code: str
    name: str
    email: str
    age: int


@app.post("/students")
def add_student(student: StudentCreate):
    # Kiểm tra code trùng
    for s in students:
        if s["code"] == student.code:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Student code already existed!"
            )

    # Kiểm tra dữ liệu
    if student.name.strip() == "":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Name must not be empty!"
        )

    if student.email.strip() == "":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email must not be empty!"
        )

    if student.age <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Age must be greater than 0!"
        )

    new_student = {
        "id": len(students) + 1,
        "code": student.code,
        "name": student.name,
        "email": student.email,
        "age": student.age
    }

    students.append(new_student)

    return {
        "message": "Add student successfully!",
        "data": new_student
    }


@app.get("/students")
def get_students(
    keyword: str = None,
    min_age: int = None,
    max_age: int = None
):
    result = students

    if keyword:
        keyword = keyword.lower()
        result = [
            s for s in result
            if keyword in s["name"].lower()
            or keyword in s["code"].lower()
            or keyword in s["email"].lower()
        ]

    if min_age is not None:
        result = [
            s for s in result
            if s["age"] >= min_age
        ]

    if max_age is not None:
        result = [
            s for s in result
            if s["age"] <= max_age
        ]

    return result


@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Student not found"
    )


@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentCreate):
    for s in students:
        if s["id"] == student_id:

            # Kiểm tra code trùng
            for item in students:
                if item["code"] == student.code and item["id"] != student_id:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="Student code already existed!"
                    )

            # Kiểm tra dữ liệu
            if student.name.strip() == "":
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Name must not be empty!"
                )

            if student.email.strip() == "":
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email must not be empty!"
                )

            if student.age <= 0:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Age must be greater than 0!"
                )

            s["code"] = student.code
            s["name"] = student.name
            s["email"] = student.email
            s["age"] = student.age

            return {
                "message": "Update student successfully!",
                "data": s
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Student not found"
    )


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            return {
                "message": "Delete student successfully!"
            }

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Student not found"
    )