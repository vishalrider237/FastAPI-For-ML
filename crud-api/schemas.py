from pydantic import BaseModel, EmailStr
from typing import Optional

class EmployeeBase(BaseModel):
    name: str
    email: EmailStr

class EmployeeCreate(EmployeeBase):
    # email: Optional[EmailStr] = None # type: ignore # mark email as optional for creation
    pass

class EmployeeUpdate(EmployeeBase):
    # email: Optional[EmailStr] = None # type: ignore # mark email as optional for update
    pass
class EmployeeOut(EmployeeBase): #get employee by id
    id: int

    class Config:
        orm_mode = True
    