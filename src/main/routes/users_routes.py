from fastapi import APIRouter, FastAPI
from fastapi.responses import JSONResponse

from src.main.validators.user_register_validator import UserRegisterValidator

users_router = APIRouter(tags=["users"])

@users_router.post("/users")
async def create_user(body: UserRegisterValidator):
    dict_body = body.dict()
    return JSONResponse(status_code=201, content={
        "message": "User created successfully", 
        "data": dict_body})

