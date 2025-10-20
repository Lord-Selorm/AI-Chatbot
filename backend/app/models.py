"""
Pydantic models for request/response validation
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, List
from datetime import datetime
from enum import Enum


class IntentType(str, Enum):
    """Possible intent classifications"""
    GREETING = "greeting"
    QUESTION = "question"
    COMMAND = "command"
    FEEDBACK = "feedback"
    CHITCHAT = "chitchat"
    FAREWELL = "farewell"
    UNKNOWN = "unknown"


class SentimentType(str, Enum):
    """Sentiment classifications"""
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"


class ChatMessage(BaseModel):
    """Incoming chat message"""
    message: str = Field(..., min_length=1, max_length=1000)
    user_id: Optional[str] = "anonymous"
    session_id: Optional[str] = None
    timestamp: Optional[datetime] = None

    class Config:
        json_schema_extra = {
            "example": {
                "message": "Hello, how are you?",
                "user_id": "user123",
                "session_id": "session456"
            }
        }


class SentimentAnalysis(BaseModel):
    """Sentiment analysis results"""
    polarity: float = Field(..., ge=-1.0, le=1.0)
    subjectivity: float = Field(..., ge=0.0, le=1.0)
    sentiment: SentimentType
    confidence: float = Field(..., ge=0.0, le=1.0)


class IntentClassification(BaseModel):
    """Intent classification results"""
    intent: IntentType
    confidence: float = Field(..., ge=0.0, le=1.0)
    all_probabilities: Dict[str, float] = {}


class ChatResponse(BaseModel):
    """Chatbot response"""
    message_id: str
    response: str
    intent: IntentClassification
    sentiment: SentimentAnalysis
    timestamp: datetime
    processing_time_ms: float
    context_used: bool = False

    class Config:
        json_schema_extra = {
            "example": {
                "message_id": "msg_123456",
                "response": "Hello! I'm doing great, thanks for asking!",
                "intent": {
                    "intent": "greeting",
                    "confidence": 0.95,
                    "all_probabilities": {
                        "greeting": 0.95,
                        "question": 0.03,
                        "chitchat": 0.02
                    }
                },
                "sentiment": {
                    "polarity": 0.8,
                    "subjectivity": 0.6,
                    "sentiment": "positive",
                    "confidence": 0.85
                },
                "timestamp": "2024-01-01T12:00:00",
                "processing_time_ms": 45.2,
                "context_used": True
            }
        }


class FeedbackRequest(BaseModel):
    """User feedback for model improvement"""
    message_id: str
    rating: int = Field(..., ge=1, le=5)
    correct_intent: Optional[IntentType] = None
    comment: Optional[str] = None


class StatsResponse(BaseModel):
    """Chatbot statistics"""
    total_messages: int
    intent_distribution: Dict[str, int]
    average_sentiment: float
    average_confidence: float
    sessions_active: int
    uptime_seconds: float
    model_accuracy: Optional[float] = None

    class Config:
        json_schema_extra = {
            "example": {
                "total_messages": 1250,
                "intent_distribution": {
                    "greeting": 300,
                    "question": 500,
                    "chitchat": 450
                },
                "average_sentiment": 0.65,
                "average_confidence": 0.82,
                "sessions_active": 15,
                "uptime_seconds": 3600.5,
                "model_accuracy": 0.89
            }
        }
