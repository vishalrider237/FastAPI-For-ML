from fastapi import FastAPI
from pydantic import BaseModel
from integration_testing.logic import is_eligibe_for_loan
app=FastAPI()

class Applicant(BaseModel):
    income:float
    age:int
    employment_status:str
    
@app.post('/loan-eligibility')
def check_eligibility(applicant:Applicant):
    eligible= is_eligibe_for_loan(applicant.income,applicant.age,applicant.employment_status)
    return {'eligible':eligible}