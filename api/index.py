from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Temporary RAM storage
students_db = []


class Student(BaseModel):
    naam: str
    umer: int
    course: str

@app.get("/")
def home():
    return {"message": "Salam! Meri FastAPI Vercel par live hai."}



# 1. CREATE: Naya student add karna
@app.post("/add-student")
def student_add_karo(student: Student):
    students_db.append(student)
    return {
        "status": "Success",
        "message": f"{student.naam} ka dakhla ho gaya!",
        "total_students": len(students_db),
    }


# 2. READ: Saare students dekhna
@app.get("/students")
def saare_students():
    return {"total": len(students_db), "students": students_db}


# 3. UPDATE: Kisi student ka data tabdeel karna (index 0, 1, 2... se)
@app.put("/update-student/{index}")
def student_update_karo(index: int, naya_data: Student):
    if index < 0 or index >= len(students_db):
        raise HTTPException(status_code=404, detail="Is number par koi student nahi hai!")
    students_db[index] = naya_data
    return {"status": "Updated", "message": f"Index {index} ka record update ho gaya!"}


# 4. DELETE: Kisi student ko list se hatana
@app.delete("/delete-student/{index}")
def student_delete_karo(index: int):
    if index < 0 or index >= len(students_db):
        raise HTTPException(status_code=404, detail="Is number par koi student nahi hai!")
    deleted_student = students_db.pop(index)
    return {"status": "Deleted", "message": f"{deleted_student.naam} ko list se hata diya gaya!"}
