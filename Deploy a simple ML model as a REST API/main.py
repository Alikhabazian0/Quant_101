# step 2 - building the api using fastapi
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI(title = "california Housing Price Prediction API")

model = joblib.load('C:\\Users\\user\\Downloads\\Data Science projects\\Deployment & AI Agents\\Deploy a simple ML model as a REST API\\california_housing_model.joblib')

class HouseFeatures(BaseModel):
    MedInc : float  # median income in block group
    HouseAge : float  # median house age in block group
    AveRooms : float  # average number of rooms per household
    AveBedrms : float  # average number of bedrooms per household
    Population : float  # block group population

    class Config:
        schema_extra = {
            "example": {
                "MedInc": 8.3252,
                "HouseAge": 41.0,
                "AveRooms": 6.9841,
                "AveBedrms": 1.0238,
                "Population": 322.0
            }
        }

@app.post("/predict")
def predict_price(features: HouseFeatures):
    """
    predicts the median house value based on input features.
    """
    input_data = pd.DataFrame([features.dict()])

    prediction = model.predict(input_data)

    predicted_value = prediction[0]

    return {"predicted_median_house_value": predicted_value}

@app.get("/")
def read_root():
    return {"message": "welcome to the california housing price prediction api!"}