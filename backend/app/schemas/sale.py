from pydantic import BaseModel

class SaleCreate(BaseModel):
    date: str
    product: str
    quantity: int
    price: float

class SaleResponse(SaleCreate):
    id: int

    class Config:
        from_attributes = True