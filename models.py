
from sqlalchemy import Column, Integer, String, Float
from app.database import Base


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False, index=True)
    author = Column(String(150), nullable=False)
    description = Column(String(1000), nullable=True)
    price = Column(Float, nullable=False, default=0.0)
    published_year = Column(Integer, nullable=True)
