from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from ...core.database import get_db
from ...schemas.channel import JoinChannel
from ...schemas.quiz import SubmitAnswer, QuizSubmission
from ...services.quiz_service import QuizService

router = APIRouter()

@router.post("/join-channel/")
def join_channel(join_data: JoinChannel, db: Session = Depends(get_db)):
    """Join a quiz channel."""
    return QuizService.join_channel(db, join_data.code, join_data.username)

@router.post("/submit-answer/")
def submit_answer(
    answer_data: SubmitAnswer,
    username: str = Query(...),
    channel_code: str = Query(...),
    db: Session = Depends(get_db)
):
    """Submit an answer to a question."""
    return QuizService.submit_answer(db, answer_data, username, channel_code)

@router.post("/submit/", response_model=QuizSubmission)
def submit_quiz(
    username: str = Query(...),
    channel_code: str = Query(...),
    db: Session = Depends(get_db)
):
    """Submit the entire quiz."""
    return QuizService.submit_quiz(db, username, channel_code)