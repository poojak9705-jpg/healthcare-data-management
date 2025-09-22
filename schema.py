from pydantic import BaseModel
from datetime import date

class PatientBase(BaseModel):
    name: str
    age: int
    condition: str
    admission_date: date

class PatientCreate(PatientBase):
    pass

class Patient(PatientBase):
    id: int

    class Config:
        orm_mode = True
