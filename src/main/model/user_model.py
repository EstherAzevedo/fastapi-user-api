from sqlalchemy import Column, Integer, String
from src.main.config.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String(50))
    age = Column(Integer)
    uf = Column(String(2))