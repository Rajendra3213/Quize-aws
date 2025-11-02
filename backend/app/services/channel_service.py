from sqlalchemy.orm import Session
from fastapi import HTTPException
from ..models.channel import Channel
from ..models.user import User
from ..schemas.channel import ChannelCreate
from ..utils.code_generator import generate_code

class ChannelService:
    @staticmethod
    def create_channel(db: Session, channel: ChannelCreate, admin_username: str) -> Channel:
        admin = db.query(User).filter(User.username == admin_username).first()
        if not admin:
            raise HTTPException(status_code=404, detail="Admin user not found")
        
        existing = db.query(Channel).filter(Channel.name == channel.name).first()
        if existing:
            raise HTTPException(status_code=409, detail="Channel name already exists")
        
        code = generate_code()
        while db.query(Channel).filter(Channel.code == code).first():
            code = generate_code()
        
        db_channel = Channel(
            name=channel.name,
            code=code,
            admin_id=admin.id
        )
        db.add(db_channel)
        db.commit()
        db.refresh(db_channel)
        return db_channel
    
    @staticmethod
    def get_channel_by_code(db: Session, code: str) -> Channel:
        channel = db.query(Channel).filter(Channel.code == code).first()
        if not channel:
            raise HTTPException(status_code=404, detail="Channel not found")
        return channel