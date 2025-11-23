"""
Suggestion generation for chat
"""
from typing import List


class SuggestionEngine:
    """Generate suggested questions for chat"""
    
    SUGGESTIONS = [
        "What is the current air quality in my area?",
        "How can I reduce my exposure to air pollution?",
        "What are the health effects of poor air quality?",
        "When is the best time to exercise outdoors?",
        "How do I report pollution in my area?",
        "What causes air pollution?",
        "How can I improve indoor air quality?",
        "What is PM2.5 and why is it dangerous?",
    ]
    
    @staticmethod
    def get_suggestions(count: int = 4) -> List[str]:
        """Get suggested questions"""
        import random
        return random.sample(SuggestionEngine.SUGGESTIONS, min(count, len(SuggestionEngine.SUGGESTIONS)))
    
    @staticmethod
    def get_contextual_suggestions(context: str, count: int = 4) -> List[str]:
        """Get contextual suggestions based on conversation"""
        # Simple keyword matching for now
        # In production, use ML model for better suggestions
        keywords = context.lower()
        
        if "air quality" in keywords or "aqi" in keywords:
            return [
                "What is a good AQI level?",
                "How is AQI calculated?",
                "What should I do when AQI is high?",
                "Where can I check air quality?"
            ]
        elif "pollution" in keywords:
            return [
                "How to report pollution?",
                "What are the types of pollution?",
                "How does pollution affect health?",
                "What can I do to reduce pollution?"
            ]
        elif "exercise" in keywords or "outdoor" in keywords:
            return [
                "When is the best time to exercise?",
                "Is it safe to exercise with high AQI?",
                "What are indoor exercise alternatives?",
                "How to protect myself during outdoor activities?"
            ]
        else:
            return SuggestionEngine.get_suggestions(count)

