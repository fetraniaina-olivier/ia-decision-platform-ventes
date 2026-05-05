from fastapi import FastAPI
from app.api.routes import sale, prediction
from app.core.database import Base, engine

# Créer les tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="IA Decision Platform API")

# Routes
app.include_router(sale.router)
app.include_router(prediction.router)

@app.get("/")
def root():
    return {"message": "API is running"}