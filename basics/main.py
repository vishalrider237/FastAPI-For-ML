from fastapi import FastAPI,HTTPException
from models import Employee
from typing import List
import asyncio
app = FastAPI()


@app.get("/wait")
async def wait():
    await asyncio.sleep(5) #non blocking sleep
    return {"message": "Finished Waiting!"}
# create an app using FastAPI to implement CRUD operations on Employees database
employee_db: List[Employee] = []

#Read all employees
@app.get("/employees", response_model=List[Employee])
def get_employees():
    return employee_db

#read specific employee based on employee id
@app.get("/employee/{employee_id}", response_model=Employee)
def get_employee(employee_id:int): 
    for employee in employee_db:
        if employee.id == employee_id:
            return employee
    raise HTTPException(status_code=404, detail="Employee not found")

# Create a new employee
@app.post("/add-employee", response_model=Employee)
def create_employee(employee: Employee):
    for emp in employee_db:
        if emp.id == employee.id:
            raise HTTPException(status_code=400, detail="Employee with this ID already exists")
    employee_db.append(employee)
    return employee

# Update an existing employee
@app.put("/update-employee/{employee_id}", response_model=Employee)
def update_employee(employee_id: int, updated_employee: Employee):
    for index, employee in enumerate(employee_db):
        if employee.id == employee_id:
            employee_db[index] = updated_employee
            return updated_employee
    raise HTTPException(status_code=404, detail="Employee not found")

# Delete an employee
@app.delete("/delete-employee/{employee_id}")
def delete_employee(employee_id: int):
    for index, employee in enumerate(employee_db):
        if employee.id == employee_id:
            del employee_db[index]
            return {"message": "Employee deleted successfully"}
    raise HTTPException(status_code=404, detail="Employee not found")

# class User(BaseModel):
#     id: int
#     name: str

# @app.get("/")
# def index():
#     return {"message": "Hello, FastAPI!"}

# @app.get("/user", response_model=User)
# def get_user():
#     return User(id=1, name="John Doe")



