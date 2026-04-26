from fastapi import FastAPI
from src.main.routes.users_routes import users_router
from src.main.config.database import Base, engine
from src.main.model.user_model import User

Base.metadata.create_all(bind=engine)

app = FastAPI(title="User API")

app.include_router(users_router)