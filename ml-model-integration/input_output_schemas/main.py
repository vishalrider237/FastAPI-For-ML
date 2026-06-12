from fastapi import FastAPI
from schemas import InputSchema, OutputSchema
from predict import make_prediction,make_batch_prediction
from typing import List
app = FastAPI()

@app.get("/")
def index():
    return {"message": "Welcome to the ML Model Prediction API!"}

@app.post("/predict",response_model=OutputSchema)
def predict(input_data:InputSchema):
    prediction=make_prediction(input_data.model_dump()) #convert the json to dictionary
    return OutputSchema(predicted_price=round(prediction, 2))

@app.post("/predict_batch",response_model=List[OutputSchema])
def predict_batch(input_data: List[InputSchema]):
    predictions = make_batch_prediction([item.model_dump() for item in input_data])
    return [OutputSchema(predicted_price=round(pred, 2)) for pred in predictions]

    