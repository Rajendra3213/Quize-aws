from sqlalchemy.orm import Session
from fastapi import HTTPException
from typing import List
import random
from ..models.question import Question
from ..models.answer import Answer
from ..schemas.question import QuestionCreate

class QuestionService:
    @staticmethod
    def create_question(db: Session, question: QuestionCreate) -> Question:
        existing = db.query(Question).filter(Question.text == question.text).first()
        if existing:
            raise HTTPException(status_code=409, detail="Question already exists")
        
        db_question = Question(**question.dict())
        db.add(db_question)
        db.commit()
        db.refresh(db_question)
        return db_question
    
    @staticmethod
    def get_all_questions(db: Session) -> List[Question]:
        return db.query(Question).all()
    
    @staticmethod
    def get_random_questions(db: Session, count: int) -> List[Question]:
        all_questions = db.query(Question).all()
        if len(all_questions) <= count:
            return all_questions
        return random.sample(all_questions, count)
    
    @staticmethod
    def update_question(db: Session, question_id: int, question_data: QuestionCreate) -> Question:
        question = db.query(Question).filter(Question.id == question_id).first()
        if not question:
            raise HTTPException(status_code=404, detail="Question not found")
        
        existing = db.query(Question).filter(
            Question.text == question_data.text, 
            Question.id != question_id
        ).first()
        if existing:
            raise HTTPException(status_code=409, detail="Question text already exists")
        
        for key, value in question_data.dict().items():
            setattr(question, key, value)
        
        db.commit()
        db.refresh(question)
        return question
    
    @staticmethod
    def delete_question(db: Session, question_id: int) -> bool:
        answers_count = db.query(Answer).filter(Answer.question_id == question_id).count()
        if answers_count > 0:
            raise HTTPException(
                status_code=400, 
                detail="Cannot delete question that has been answered"
            )
        
        question = db.query(Question).filter(Question.id == question_id).first()
        if not question:
            raise HTTPException(status_code=404, detail="Question not found")
        
        db.delete(question)
        db.commit()
        return True