from sqlalchemy.orm import Session
from fastapi import HTTPException
from datetime import datetime
from ..models.user import User
from ..models.channel import Channel
from ..models.participant import Participant
from ..models.answer import Answer
from ..models.question import Question
from ..schemas.quiz import SubmitAnswer

class QuizService:
    @staticmethod
    def join_channel(db: Session, code: str, username: str) -> dict:
        channel = db.query(Channel).filter(Channel.code == code).first()
        if not channel:
            raise HTTPException(status_code=404, detail="Channel not found")
        
        user = db.query(User).filter(User.username == username).first()
        if not user:
            from ..services.user_service import UserService
            from ..schemas.user import UserCreate
            user = UserService.create_user(db, UserCreate(username=username))
        
        existing = db.query(Participant).filter(
            Participant.user_id == user.id,
            Participant.channel_id == channel.id
        ).first()
        
        if existing:
            if existing.quiz_submitted:
                raise HTTPException(status_code=400, detail="Quiz already completed")
            existing.quiz_started_at = datetime.utcnow()
            db.commit()
            participant = existing
        else:
            participant = Participant(
                user_id=user.id,
                channel_id=channel.id,
                quiz_started_at=datetime.utcnow()
            )
            db.add(participant)
            db.commit()
            db.refresh(participant)
        
        return {
            "message": "Joined successfully",
            "channel": channel.name,
            "quiz_started_at": participant.quiz_started_at.isoformat()
        }
    
    @staticmethod
    def submit_answer(db: Session, answer_data: SubmitAnswer, username: str, channel_code: str) -> dict:
        user = db.query(User).filter(User.username == username).first()
        channel = db.query(Channel).filter(Channel.code == channel_code).first()
        
        if not user or not channel:
            raise HTTPException(status_code=404, detail="User or channel not found")
        
        participant = db.query(Participant).filter(
            Participant.user_id == user.id,
            Participant.channel_id == channel.id
        ).first()
        
        if not participant:
            raise HTTPException(status_code=404, detail="Participant not found")
        
        question = db.query(Question).filter(Question.id == answer_data.question_id).first()
        if not question:
            raise HTTPException(status_code=404, detail="Question not found")
        
        is_correct = question.correct_answer == answer_data.selected_answer
        
        existing_answer = db.query(Answer).filter(
            Answer.participant_id == participant.id,
            Answer.question_id == answer_data.question_id
        ).first()
        
        if existing_answer:
            existing_answer.selected_answer = answer_data.selected_answer
            existing_answer.is_correct = is_correct
            participant.score = db.query(Answer).filter(
                Answer.participant_id == participant.id,
                Answer.is_correct == True
            ).count()
        else:
            answer = Answer(
                participant_id=participant.id,
                question_id=answer_data.question_id,
                selected_answer=answer_data.selected_answer,
                is_correct=is_correct
            )
            db.add(answer)
            if is_correct:
                participant.score += 1
        
        db.commit()
        return {"correct": is_correct, "score": participant.score}
    
    @staticmethod
    def submit_quiz(db: Session, username: str, channel_code: str) -> dict:
        user = db.query(User).filter(User.username == username).first()
        channel = db.query(Channel).filter(Channel.code == channel_code).first()
        
        if not user or not channel:
            raise HTTPException(status_code=404, detail="User or channel not found")
        
        participant = db.query(Participant).filter(
            Participant.user_id == user.id,
            Participant.channel_id == channel.id
        ).first()
        
        if not participant:
            raise HTTPException(status_code=404, detail="Participant not found")
        
        participant.quiz_submitted = True
        db.commit()
        
        return {"message": "Quiz submitted successfully", "final_score": participant.score}