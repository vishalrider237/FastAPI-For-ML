from fastapi import FastAPI,Depends,HTTPException,Header
app=FastAPI()

API_KEYS='my-secret-key'

def get_api_key(api_key:str=Header(...)):
    if api_key!=API_KEYS:
        raise HTTPException(status_code=403,detail='Unauthorized')
    return api_key

@app.get('/get-data')
def get_data(api_key:str=Depends(get_api_key)):
    return {'output':'Acess Granted'}