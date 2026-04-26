from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from src.main.validators.user_register_validator import UserRegisterValidator
from src.main.config.database import SessionLocal
from src.main.model.user_model import User

users_router = APIRouter(prefix="/users", tags=["users"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@users_router.get("/")
def list_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
   
    return [
        {
            "id": user.id,
            "user_name": user.user_name,
            "age": user.age,
            "uf": user.uf
        }
        for user in users
    ]

@users_router.post("/")
def create_user(body: UserRegisterValidator, db: Session = Depends(get_db)):
    user = User(**body.dict())

    db.add(user)
    db.commit()
    db.refresh(user)

    return {
        "message": "User created successfully",
        "data": {
            "id": user.id,
            "user_name": user.user_name,
            "age": user.age,
            "uf": user.uf
        }
    }