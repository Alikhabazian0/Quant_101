# step 2 - build the API Endpoint
# main.py

from fastapi import FastAPI
import joblib
from pydantic import BaseModel
import numpy as np

# 1. create a FastAPI app instance
app = FastAPI(title = "California Housing Price Predictior")

# 2. load the trained model
model = joblib.load("housing_model.pkl")

# 3. define the request body structure using pydantic
# these are the features our model was trainnde on.
class HousingFeatures(BaseModel):
    MedInc: float
    HouseAge: float
    AveRooms: float
    AveBedrms: float
    Population: float
    AveOccoup: float
    Latitude: float
    Longitude: float

# 4. define the prediction endpoint
@app.post("/predict", tags=["Predictions"])
async def predict_price(features: HousingFeatures):

    
    # convert the input data from the request into a numpy array
    # the "order" of features must be the same as during training.
    data = np.array([[
        features.MedInc,
        features.HouseAge,
        features.AveRooms,
        features.AveBedrms,
        features.Population,
        features.AveOccoup,
        features.Latitude,
        features.Longitude
    ]])

    # make a prediction
    # the output is a price in units of 100,000 USD
    prediction = model.predict(data)[0]

    # return the prediction
    return {"predicted_median_value": f"${prediction * 100000:.2f}"}

# root endpoint
@app.get("/", tags=["General"])
async def read_root():
    return {"message": "Welcome to the California Housing Price Predictor API!"}