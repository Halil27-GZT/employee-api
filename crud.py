from sqlalchemy.orm import Session
from database import EmployeeDB
from models import EmployeeCreate, EmployeeUpdate
from datetime import datetime

# CREATE
def create_employee(db: Session, employee: EmployeeCreate):
    existing = db.query(EmployeeDB).filter(EmployeeDB.email == employee.email).first()
    if existing:
        raise ValueError("Email bereits vergeben")
    db_employee = EmployeeDB(
        name=employee.name,
        email=employee.email,
        position=employee.position,
        start_date=employee.start_date,
        salary=employee.salary,
        created_at=datetime.utcnow()
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee

# READ ALL
def get_all_employees(db: Session):
    return db.query(EmployeeDB).all()

# READ ONE
def get_employee(db: Session, employee_id: int):
    return db.query(EmployeeDB).filter(EmployeeDB.id == employee_id).first()

# UPDATE
def update_employee(db: Session, employee_id: int, update_data: EmployeeUpdate):
    employee = db.query(EmployeeDB).filter(EmployeeDB.id == employee_id).first()
    if not employee:
        return None
    for key, value in update_data.dict(exclude_unset=True).items():
        setattr(employee, key, value)
    employee.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(employee)
    return employee

# DELETE
def delete_employee(db: Session, employee_id: int):
    employee = db.query(EmployeeDB).filter(EmployeeDB.id == employee_id).first()
    if employee:
        db.delete(employee)
        db.commit()
        return True
    return False
