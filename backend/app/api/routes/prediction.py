from fastapi import APIRouter
from app.services.prediction import predict_sales

router = APIRouter(prefix="/predict", tags=["Prediction"])

@router.post("/")
def predict(data: list):
    result = predict_sales(data)
    return {"prediction": result}