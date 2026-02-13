from pydantic import BaseModel

class StudentBase(BaseModel):
    name: str
    age: int

class StudentCreate(StudentBase):
    id: int

class StudentResponse(StudentBase):
    id: int


    class Config:
        from_attributes = True  
