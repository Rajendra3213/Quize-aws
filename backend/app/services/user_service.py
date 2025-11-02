from sqlalchemy.orm import Session
from fastapi import HTTPException
from ..models.user import User
from ..schemas.user import UserCreate
from ..core.security import get_password_hash, verify_password

class UserService:
    @staticmethod
    def create_user(db: Session, user: UserCreate) -> User:
        existing_user = db.query(User).filter(User.username == user.username).first()
        if existing_user:
            raise HTTPException(status_code=409, detail="Username already exists")
        
        password = user.password or "defaultpass"
        hashed_password = get_password_hash(password)
        
        db_user = User(
            username=user.username,
            password=hashed_password,
            is_admin=user.is_admin
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    
    @staticmethod
    def authenticate_user(db: Session, username: str, password: str) -> User:
        user = db.query(User).filter(User.username == username).first()
        if not user or not verify_password(password, user.password):
            raise HTTPException(status_code=401, detail="Invalid credentials")
        return user
    
    @staticmethod
    def get_user_by_username(db: Session, username: str) -> User:
        return db.query(User).filter(User.username == username).first()