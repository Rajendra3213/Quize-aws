from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from ...core.database import get_db
from ...schemas.question import QuestionResponse
from ...services.question_service import QuestionService

router = APIRouter()

@router.get("/", response_model=List[QuestionResponse])
def get_questions(db: Session = Depends(get_db)):
    """Get all questions."""
    return QuestionService.get_all_questions(db)

@router.get("/random/{count}", response_model=List[QuestionResponse])
def get_random_questions(count: int, db: Session = Depends(get_db)):
    """Get random questions."""
    return QuestionService.get_random_questions(db, count)