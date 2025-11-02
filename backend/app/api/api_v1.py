from fastapi import APIRouter
from .endpoints import users, channels, questions, quiz, admin

api_router = APIRouter()

api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(channels.router, prefix="/channels", tags=["channels"])
api_router.include_router(questions.router, prefix="/questions", tags=["questions"])
api_router.include_router(quiz.router, prefix="/quiz", tags=["quiz"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])