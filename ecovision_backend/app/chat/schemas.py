"""
Pydantic schemas for chat
"""
from pydantic import BaseModel
from typing import Optional, List, Dict
from datetime import datetime


class MessageRequest(BaseModel):
    """Schema for sending message"""
    content: str
    session_id: Optional[str] = None


class MessageResponse(BaseModel):
    """Schema for message response"""
    id: str
    content: str
    is_user: bool
    session_id: Optional[str] = None
    metadata: Optional[Dict] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


class ChatHistoryResponse(BaseModel):
    """Schema for chat history response"""
    messages: List[MessageResponse]
    total: int
    limit: int
    offset: int

