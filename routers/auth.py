from fastapi import APIRouter, HTTPException
from sqlmodel import Session, select
from database import engine
from models import Student, Driver
from pydantic import BaseModel, EmailStr

router = APIRouter(prefix="/auth", tags=["Auth"])


class StudentAuth(BaseModel):
    email: EmailStr
    password: str


class DriverAuth(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    phone_number: str
    car_model: str
    car_plate: str


@router.post("/signup/student")
def signup_student(data: StudentAuth):
    with Session(engine) as session:
        existing = session.exec(select(Student).where(Student.email == data.email)).first()
        if existing:
            raise HTTPException(status_code=400, detail="Email already registered.")
        
        student = Student(email=data.email, password=data.password)
        session.add(student)
        session.commit()
        session.refresh(student)
        return {"message": "Student signup successful", "student_id": student.id}


@router.post("/signup/driver")
def signup_driver(data: DriverAuth):
    with Session(engine) as session:
        existing = session.exec(select(Driver).where(Driver.email == data.email)).first()
        if existing:
            raise HTTPException(status_code=400, detail="Email already registered.")
        
        driver = Driver(
            full_name=data.full_name,
            email=data.email,
            password=data.password,
            phone_number=data.phone_number,
            car_model=data.car_model,
            car_plate=data.car_plate
        )
        session.add(driver)
        session.commit()
        session.refresh(driver)
        return {"message": "Driver signup successful", "driver_id": driver.id}


@router.post("/login/student")
def login_student(data: StudentAuth):
    with Session(engine) as session:
        student = session.exec(
            select(Student).where(Student.email == data.email, Student.password == data.password)
        ).first()
        if not student:
            raise HTTPException(status_code=400, detail="Invalid email or password.")
        return {"message": "Student login successful", "student_id": student.id}



@router.post("/login/driver")
def login_driver(data: DriverAuth):
    with Session(engine) as session:
        driver = session.exec(
            select(Driver).where(Driver.email == data.email, Driver.password == data.password)
        ).first()
        if not driver:
            raise HTTPException(status_code=400, detail="Invalid email or password.")
        return {"message": "Driver login successful", "driver_id": driver.id}
