"""
AI Chatbot using LangChain
"""
from typing import Optional, Dict
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, AIMessage, SystemMessage
from langchain.memory import ConversationBufferMemory
from app.config import settings
import uuid


class ChatBot:
    """AI Chatbot service"""
    
    def __init__(self):
        self.llm = None
        if settings.OPENAI_API_KEY:
            try:
                self.llm = ChatOpenAI(
                    temperature=0.7,
                    model_name="gpt-3.5-turbo",
                    openai_api_key=settings.OPENAI_API_KEY
                )
            except Exception as e:
                print(f"Error initializing LLM: {e}")
        
        self.system_prompt = """You are an AI assistant for EcoVision, an air quality monitoring app.
You help users understand air quality, pollution, and environmental health.
Be friendly, informative, and provide actionable advice.
If asked about specific locations, suggest using the app's location features.
Keep responses concise and helpful."""
    
    async def get_response(
        self,
        user_message: str,
        conversation_history: Optional[list] = None,
        context: Optional[Dict] = None
    ) -> str:
        """Get AI response to user message"""
        if not self.llm:
            # Fallback response if LLM not available
            return self._get_fallback_response(user_message)
        
        try:
            messages = [SystemMessage(content=self.system_prompt)]
            
            # Add conversation history
            if conversation_history:
                for msg in conversation_history[-5:]:  # Last 5 messages for context
                    if msg.get("is_user"):
                        messages.append(HumanMessage(content=msg["content"]))
                    else:
                        messages.append(AIMessage(content=msg["content"]))
            
            # Add current user message
            messages.append(HumanMessage(content=user_message))
            
            # Get response
            response = await self.llm.agenerate([messages])
            return response.generations[0][0].text.strip()
        except Exception as e:
            print(f"Error getting chatbot response: {e}")
            return self._get_fallback_response(user_message)
    
    def _get_fallback_response(self, user_message: str) -> str:
        """Fallback response when LLM is not available"""
        message_lower = user_message.lower()
        
        if "air quality" in message_lower or "aqi" in message_lower:
            return "Air quality is measured using the Air Quality Index (AQI). AQI values range from 0-500, with lower values indicating better air quality. You can check the current AQI in your area using the app's location feature."
        elif "pollution" in message_lower:
            return "Pollution can come from various sources like vehicles, factories, and construction. You can report pollution incidents through the app's report feature. Would you like to know more about reporting?"
        elif "health" in message_lower:
            return "Poor air quality can affect your health, especially for sensitive groups. When AQI is high, it's best to limit outdoor activities and use air purifiers indoors."
        else:
            return "I'm here to help you with air quality and environmental questions. You can ask me about AQI, pollution, health effects, or how to use the app features."


chatbot = ChatBot()

