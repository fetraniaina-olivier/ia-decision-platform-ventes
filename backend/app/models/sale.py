from sqlalchemy import Column, Integer, String, Float
from app.core.database import Base

class Sale(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(String)
    product = Column(String)
    quantity = Column(Integer)
    price = Column(Float)