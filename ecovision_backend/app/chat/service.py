"""
Chat business logic
"""
from sqlalchemy.orm import Session
from typing import List, Optional
from app.chat.models import Message
from app.chat.chatbot import chatbot
from app.chat.suggestion_engine import SuggestionEngine
from app.auth.models import User
import uuid


class ChatService:
    """Chat service"""
    
    @staticmethod
    async def send_message(
        db: Session,
        user: User,
        content: str,
        session_id: Optional[str] = None
    ) -> tuple[Message, Message]:
        """Send user message and get bot response"""
        # Create or use session ID
        if not session_id:
            session_id = str(uuid.uuid4())
        
        # Save user message
        user_message = Message(
            user_id=user.id,
            content=content,
            is_user=True,
            session_id=session_id
        )
        db.add(user_message)
        db.flush()
        
        # Get conversation history
        history = ChatService._get_conversation_history(db, user.id, session_id)
        
        # Get bot response
        bot_response_text = await chatbot.get_response(content, history)
        
        # Save bot response
        bot_message = Message(
            user_id=user.id,
            content=bot_response_text,
            is_user=False,
            session_id=session_id,
            metadata={
                "suggestions": SuggestionEngine.get_contextual_suggestions(content)
            }
        )
        db.add(bot_message)
        db.commit()
        
        db.refresh(user_message)
        db.refresh(bot_message)
        
        return user_message, bot_message
    
    @staticmethod
    def _get_conversation_history(
        db: Session,
        user_id: str,
        session_id: str,
        limit: int = 10
    ) -> List[dict]:
        """Get conversation history"""
        messages = db.query(Message).filter(
            Message.user_id == user_id,
            Message.session_id == session_id
        ).order_by(Message.created_at.desc()).limit(limit).all()
        
        return [
            {
                "content": msg.content,
                "is_user": msg.is_user
            }
            for msg in reversed(messages)
        ]
    
    @staticmethod
    def get_chat_history(
        db: Session,
        user_id: str,
        session_id: Optional[str] = None,
        limit: int = 50,
        offset: int = 0
    ) -> tuple[List[Message], int]:
        """Get chat history for user"""
        query = db.query(Message).filter(Message.user_id == user_id)
        
        if session_id:
            query = query.filter(Message.session_id == session_id)
        
        total = query.count()
        messages = query.order_by(Message.created_at.desc()).offset(offset).limit(limit).all()
        
        return list(reversed(messages)), total
    
    @staticmethod
    def delete_session(
        db: Session,
        user_id: str,
        session_id: str
    ) -> bool:
        """Delete chat session"""
        deleted = db.query(Message).filter(
            Message.user_id == user_id,
            Message.session_id == session_id
        ).delete()
        
        db.commit()
        return deleted > 0

