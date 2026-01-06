from sqlalchemy import Column, Integer, String
from app.db.base import Base

class Book(Base):
    __tablename__ = "authors"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100))
    name = Column(String(100))
