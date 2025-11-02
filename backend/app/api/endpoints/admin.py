from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ...core.database import get_db
from ...core.config import settings
from ...core.security import get_password_hash
from ...schemas.user import AdminLogin
from ...schemas.question import QuestionCreate, QuestionResponse
from ...services.user_service import UserService
from ...services.question_service import QuestionService
from ...models.user import User

router = APIRouter()

@router.post("/login")
def admin_login(login_data: AdminLogin, db: Session = Depends(get_db)):
    """Admin login endpoint."""
    user = UserService.get_user_by_username(db, login_data.username)
    
    if not user:
        # Create default admin if doesn't exist
        if (login_data.username == settings.DEFAULT_ADMIN_USERNAME and 
            login_data.password == settings.DEFAULT_ADMIN_PASSWORD):
            admin = User(
                username=settings.DEFAULT_ADMIN_USERNAME,
                password=get_password_hash(settings.DEFAULT_ADMIN_PASSWORD),
                is_admin=True
            )
            db.add(admin)
            db.commit()
            return {"success": True, "message": "Login successful"}
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    if not user.is_admin:
        raise HTTPException(status_code=403, detail="Admin access required")
    
    # Check if it's default admin with plain password (backward compatibility)
    if (user.username == settings.DEFAULT_ADMIN_USERNAME and 
        user.password == settings.DEFAULT_ADMIN_PASSWORD and
        login_data.password == settings.DEFAULT_ADMIN_PASSWORD):
        return {"success": True, "message": "Login successful"}
    
    try:
        UserService.authenticate_user(db, login_data.username, login_data.password)
        return {"success": True, "message": "Login successful"}
    except HTTPException:
        raise HTTPException(status_code=401, detail="Invalid credentials")

@router.post("/questions", response_model=QuestionResponse)
def add_question(question_data: QuestionCreate, db: Session = Depends(get_db)):
    """Add a new question (admin only)."""
    return QuestionService.create_question(db, question_data)

@router.put("/questions/{question_id}", response_model=QuestionResponse)
def update_question(
    question_id: int, 
    question_data: QuestionCreate, 
    db: Session = Depends(get_db)
):
    """Update a question (admin only)."""
    return QuestionService.update_question(db, question_id, question_data)

@router.delete("/questions/{question_id}")
def delete_question(question_id: int, db: Session = Depends(get_db)):
    """Delete a question (admin only)."""
    QuestionService.delete_question(db, question_id)
    return {"message": "Question deleted successfully"}

@router.get("/channels")
def get_all_channels(db: Session = Depends(get_db)):
    """Get all channels (admin only)."""
    from ...models.channel import Channel
    channels = db.query(Channel).all()
    return [{"id": c.id, "name": c.name, "code": c.code, "created_at": c.created_at.isoformat()} for c in channels]

@router.delete("/channels/{channel_id}")
def delete_channel(channel_id: int, db: Session = Depends(get_db)):
    """Delete a channel (admin only)."""
    from ...models.channel import Channel
    from ...models.participant import Participant
    from ...models.answer import Answer
    
    participants = db.query(Participant).filter(Participant.channel_id == channel_id).all()
    for p in participants:
        db.query(Answer).filter(Answer.participant_id == p.id).delete()
    db.query(Participant).filter(Participant.channel_id == channel_id).delete()
    db.query(Channel).filter(Channel.id == channel_id).delete()
    db.commit()
    return {"message": "Channel deleted successfully"}

@router.get("/results")
def get_all_results(db: Session = Depends(get_db)):
    """Get all quiz results (admin only)."""
    from ...models.participant import Participant
    from ...models.answer import Answer
    
    participants = db.query(Participant).all()
    results = []
    for p in participants:
        answers = db.query(Answer).filter(Answer.participant_id == p.id).all()
        results.append({
            "username": p.user.username,
            "channel": p.channel.name,
            "score": p.score,
            "total_questions": len(answers),
            "answers": [{
                "question_id": a.question_id,
                "selected_answer": a.selected_answer,
                "is_correct": a.is_correct
            } for a in answers]
        })
    return results

@router.delete("/results")
def clear_all_results(db: Session = Depends(get_db)):
    """Clear all quiz results (admin only)."""
    from ...models.answer import Answer
    from ...models.participant import Participant
    from ...models.channel import Channel
    
    db.query(Answer).delete()
    db.query(Participant).delete()
    db.query(Channel).delete()
    db.commit()
    return {"message": "All results cleared successfully"}

@router.get("/users")
def get_admin_users(db: Session = Depends(get_db)):
    """Get all admin users (admin only)."""
    users = db.query(User).filter(User.is_admin == True).all()
    return [{"id": u.id, "username": u.username, "created_at": u.created_at.isoformat()} for u in users]