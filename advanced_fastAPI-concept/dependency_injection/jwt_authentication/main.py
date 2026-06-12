from fastapi import FastAPI,Depends,HTTPException
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from auth import create_access_token,decode_token
from utils import get_user,verify_password

app=FastAPI()
oauth2_schema=OAuth2PasswordBearer(tokenUrl='token')

@app.post('/token')
def login(form_data:OAuth2PasswordRequestForm=Depends()):
    user_dict=get_user(form_data.username)
    if not user_dict:
        raise HTTPException(400,detail='Invalid user')
    if not verify_password(form_data.password,user_dict['hashed_password']):
        raise HTTPException(400,detail='Invalid password!')
    acess_token=create_access_token(data={'sub':form_data.username})
    return {'access_token':acess_token,'token_type':'bearer'}

@app.get('/users')
def read_users(token:str=Depends(oauth2_schema)):
    username=decode_token(token)
    return {'username':username}
 