from fastapi import FastAPI
from src.inference import predict

app = FastAPI()

@app.post("/predict")
def predict_api(data: dict):
    return {"churn_probability": "model loaded in deployment environment"}