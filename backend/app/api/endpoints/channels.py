from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from ...core.database import get_db
from ...schemas.channel import ChannelCreate, ChannelResponse
from ...services.channel_service import ChannelService

router = APIRouter()

@router.post("/", response_model=ChannelResponse)
def create_channel(
    channel: ChannelCreate, 
    admin_username: str = Query(..., description="Admin username"),
    db: Session = Depends(get_db)
):
    """Create a new channel."""
    return ChannelService.create_channel(db, channel, admin_username)