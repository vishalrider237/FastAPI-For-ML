from pydantic import BaseModel,Field,StrictInt
from typing import Optional
class Employee(BaseModel):
    id: int=Field(...,gt=0, description="The ID of the employee, must be a positive integer")
    name: str =Field(...,min_length=3,max_length=30, description="The name of the employee, must be a non-empty string") 
    department: str=Field(...,min_length=3,max_length=30, description="The department of the employee, must be a non-empty string")
    age: Optional[StrictInt]=Field(default=None, ge=21, description="The age of the employee, must be a non-negative integer")