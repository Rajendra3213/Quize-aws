from pydantic import BaseModel, validator
from datetime import datetime

class ChannelBase(BaseModel):
    name: str

class ChannelCreate(ChannelBase):
    @validator('name')
    def name_must_be_valid(cls, v):
        if len(v) < 3:
            raise ValueError('Channel name must be at least 3 characters')
        return v

class ChannelResponse(ChannelBase):
    id: int
    code: str
    admin_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class JoinChannel(BaseModel):
    code: str
    username: str
    
    @validator('code')
    def code_must_be_valid(cls, v):
        if len(v) != 6:
            raise ValueError('Channel code must be 6 characters')
        return v.upper()