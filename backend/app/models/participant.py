from sqlalchemy import Column, Integer, ForeignKey, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from ..core.database import Base

class Participant(Base):
    __tablename__ = "participants"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    channel_id = Column(Integer, ForeignKey("channels.id"), nullable=False)
    score = Column(Integer, default=0)
    quiz_started_at = Column(DateTime, default=datetime.utcnow)
    quiz_submitted = Column(Boolean, default=False)
    
    user = relationship("User", back_populates="participants")
    channel = relationship("Channel", back_populates="participants")