from sqlalchemy.orm import Session
from schemas import EmployeeCreate, EmployeeUpdate, EmployeeOut
import models,schemas

def get_employees(db: Session):
    return db.query(models.Employee).all()

def get_employee(db:Session,employee_id:int):
    return (
        db.query(models.Employee).filter(models.Employee.id == employee_id).first() # by saying first it will return first instance of the employee with that id if it exists otherwise it will return none
    )

def create_employee(db:Session,employee:EmployeeCreate):
    db_employee=models.Employee(
        name=employee.name,
        email=employee.email
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee

def update_employee(db:Session,employee_id:int,employee:EmployeeUpdate):
    db_employee=db.query(models.Employee).filter(models.Employee.id==employee_id).first()
    if db_employee is None:
        return None
    db_employee.name=employee.name # type: ignore
    db_employee.email=employee.email # type: ignore
    db.commit()
    db.refresh(db_employee)
    return db_employee

def delete_employee(db:Session,employee_id:int):
    db_employee=db.query(models.Employee).filter(models.Employee.id==employee_id).first()
    if db_employee is None:
        return None
    db.delete(db_employee)
    db.commit()
    return db_employee
