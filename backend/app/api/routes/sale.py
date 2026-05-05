from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.sale import SaleCreate
from app.crud.sale import create_sale, get_sales
from app.core.database import SessionLocal

router = APIRouter(prefix="/sales", tags=["Sales"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def add_sale(sale: SaleCreate, db: Session = Depends(get_db)):
    return create_sale(db, sale)

@router.get("/")
def read_sales(db: Session = Depends(get_db)):
    return get_sales(db)