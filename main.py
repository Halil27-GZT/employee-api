from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import crud, models
from database import get_db

app = FastAPI(
    title="Employee Management API",
    description="REST API für Mitarbeiterverwaltung",
    version="1.0.0"
)

# Healthcheck
@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "employee-api"}

# CREATE
@app.post("/employees", response_model=models.Employee, status_code=status.HTTP_201_CREATED)
def create_employee(employee: models.EmployeeCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_employee(db=db, employee=employee)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

# READ ALL
@app.get("/employees", response_model=List[models.Employee])
def get_employees(db: Session = Depends(get_db)):
    return crud.get_all_employees(db)

# READ ONE
@app.get("/employees/{employee_id}", response_model=models.Employee)
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = crud.get_employee(db, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Mitarbeiter nicht gefunden")
    return employee

# UPDATE
@app.put("/employees/{employee_id}", response_model=models.Employee)
def update_employee(employee_id: int, update_data: models.EmployeeUpdate, db: Session = Depends(get_db)):
    updated = crud.update_employee(db, employee_id, update_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Mitarbeiter nicht gefunden")
    return updated

# DELETE
@app.delete("/employees/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    success = crud.delete_employee(db, employee_id)
    if not success:
        raise HTTPException(status_code=404, detail="Mitarbeiter nicht gefunden")
