from fastapi import FastAPI, HTTPException,Depends
from sqlalchemy.orm import Session
from app.model.student import Student
from app.schema.student import StudentBase, StudentCreate, StudentResponse
from app.database import engine, SessionLocal ,Base

# CREATE TABLE
Base.metadata.create_all(bind=engine)


app = FastAPI()


# DEPENDENCY TO GET DATABASE SESSION

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        

# **POST**

@app.post("/student",response_model= StudentResponse)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    existing_student = db.query(Student).filter(Student.id == student.id).first()
    if existing_student:
         raise HTTPException(status_code=400, detail="Student already exists")
    
    new_student =Student(**student.dict())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student



# **GET**
@app.get("/student",response_model=list[StudentResponse])
def get_Student(db : Session = Depends(get_db)):
    return db.query(Student).all()


# **PUt**

@app.put("/student/{student_id}", response_model=StudentResponse)
def update_student(student_id : int,updated: StudentBase ,db : Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    student.name = updated.name
    student.age = updated.age
    db.commit()
    db.refresh(student)
    return student
             



# **DELETE**


@app.delete("/student/{student_id}")
def delete_student(student_id : int, db : Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully"}
            

    