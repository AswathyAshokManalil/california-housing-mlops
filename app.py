from fastapi import FastAPI
from pydantic import BaseModel, FiniteFloat
from pathlib import Path

import pickle
import pandas as pd

app = FastAPI(
    title="California Housing Price Prediction",
    version="1.0.0"
)

# Load saved ML model
model_path = Path(__file__).parent / "model.pkl"

with open(model_path, "rb") as file:
    model = pickle.load(file)


# Define input schema
class HousingInput(BaseModel):
    MedInc: FiniteFloat
    HouseAge: FiniteFloat
    AveRooms: FiniteFloat
    AveBedrms: FiniteFloat
    Population: FiniteFloat
    AveOccup: FiniteFloat
    Latitude: FiniteFloat
    Longitude: FiniteFloat


# Feature order
FEATURES = [
    "MedInc",
    "HouseAge",
    "AveRooms",
    "AveBedrms",
    "Population",
    "AveOccup",
    "Latitude",
    "Longitude"
]


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "California Housing Prediction API"
    }


# Health check endpoint
@app.get("/health")
def health():
    return {"status": "healthy"}


# Prediction endpoint
@app.post("/predict")
def predict(data: HousingInput):

    input_df = pd.DataFrame(
        [data.model_dump()],
        columns=FEATURES
    )

    prediction = float(model.predict(input_df)[0])

    return {
        "predicted_price_usd": round(
            prediction * 100000, 2
        ),
        "model_version": "1.0.0"
    }