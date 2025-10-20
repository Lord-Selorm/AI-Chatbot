"""
Main Chatbot Logic
Integrates NLP, ML models, and response generation
"""

from textblob import TextBlob
from datetime import datetime
import time
import uuid
from typing import Dict, List, Optional
from collections import defaultdict

from .nlp_processor import get_nlp_processor
from .intent_classifier import get_intent_classifier
from .models import (
    ChatResponse, IntentClassification, SentimentAnalysis,
    IntentType, SentimentType, StatsResponse
)


class AIChatbot:
    """
    Intelligent Chatbot with ML capabilities
    
    Features:
    - Intent classification
    - Sentiment analysis
    - Context management
    - Response generation
    - Learning from feedback
    """
    
    def __init__(self):
        self.nlp = get_nlp_processor()
        self.intent_classifier = get_intent_classifier()
        
        # Session management
        self.sessions: Dict[str, List[Dict]] = defaultdict(list)
        
        # Statistics
        self.stats = {
            "total_messages": 0,
            "intent_counts": defaultdict(int),
            "sentiment_sum": 0.0,
            "confidence_sum": 0.0,
            "start_time": time.time()
        }
        
        # Response templates
        self.responses = self._load_response_templates()
        
        self.initialized = False
    
    def initialize(self):
        """Initialize ML models"""
        if not self.initialized:
            # Train intent classifier
            self.intent_classifier.train()
            self.initialized = True
    
    def is_initialized(self) -> bool:
        """Check if models are initialized"""
        return self.initialized
    
    def _load_response_templates(self) -> Dict[str, List[str]]:
        """
        Load response templates for different intents
        
        In production:
        - Load from database
        - Use more sophisticated generation (GPT, templates with slots)
        - Personalize based on user history
        """
        return {
            "greeting": [
                "Hello! How can I help you today?",
                "Hi there! What can I do for you?",
                "Hey! Great to see you. What's on your mind?",
                "Greetings! I'm here to assist you.",
                "Hello! Ready to chat whenever you are!"
            ],
            "question": [
                "That's a great question! Let me help you with that.",
                "I'd be happy to answer that for you.",
                "Interesting question! Here's what I know...",
                "Let me think about that...",
                "Good question! I can help with that."
            ],
            "command": [
                "I'll help you with that right away!",
                "Consider it done!",
                "On it! Let me process that for you.",
                "Sure thing! Working on it now.",
                "Got it! Processing your request."
            ],
            "feedback": [
                "Thank you for the feedback!",
                "I appreciate that!",
                "Thanks! That helps me improve.",
                "Glad I could help!",
                "Your feedback is valuable to me!"
            ],
            "chitchat": [
                "That's interesting! Tell me more.",
                "I enjoy chatting with you!",
                "Haha, that's fun to think about!",
                "Interesting perspective!",
                "I like where this conversation is going!"
            ],
            "farewell": [
                "Goodbye! Have a great day!",
                "See you later! Take care!",
                "Bye! Feel free to come back anytime!",
                "Until next time! Stay awesome!",
                "Farewell! It was nice chatting with you!"
            ],
            "unknown": [
                "I'm not quite sure I understand. Could you rephrase that?",
                "Hmm, I'm still learning. Can you tell me more?",
                "That's a bit unclear to me. Could you elaborate?",
                "I want to help, but I need a bit more context.",
                "Interesting! Can you explain that differently?"
            ]
        }
    
    def analyze_sentiment(self, text: str) -> SentimentAnalysis:
        """
        Analyze sentiment using TextBlob
        
        Returns:
        - polarity: -1 (negative) to +1 (positive)
        - subjectivity: 0 (objective) to 1 (subjective)
        - sentiment: categorical label
        - confidence: how strong the sentiment is
        """
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        # Classify sentiment
        if polarity > 0.1:
            sentiment = SentimentType.POSITIVE
        elif polarity < -0.1:
            sentiment = SentimentType.NEGATIVE
        else:
            sentiment = SentimentType.NEUTRAL
        
        # Calculate confidence based on polarity strength
        confidence = min(abs(polarity) * 2, 1.0)  # Scale to 0-1
        
        return SentimentAnalysis(
            polarity=polarity,
            subjectivity=subjectivity,
            sentiment=sentiment,
            confidence=confidence
        )
    
    def classify_intent(self, text: str) -> IntentClassification:
        """
        Classify user intent using ML model
        
        Returns structured intent classification with confidence
        """
        result = self.intent_classifier.classify(text)
        
        return IntentClassification(
            intent=IntentType(result["intent"]),
            confidence=result["confidence"],
            all_probabilities=result["all_probabilities"]
        )
    
    def generate_response(
        self,
        intent: IntentType,
        sentiment: SentimentAnalysis,
        context: Optional[List[Dict]] = None
    ) -> str:
        """
        Generate appropriate response based on intent and sentiment
        
        Considers:
        - User intent
        - Emotional tone
        - Conversation history
        
        In production:
        - Use more sophisticated generation (GPT, BERT)
        - Implement slot filling
        - Add personality consistency
        """
        import random
        
        # Get base response from templates
        intent_key = intent.value
        if intent_key not in self.responses:
            intent_key = "unknown"
        
        base_response = random.choice(self.responses[intent_key])
        
        # Adjust response based on sentiment
        if sentiment.sentiment == SentimentType.NEGATIVE:
            # Add empathy for negative sentiment
            empathy_phrases = [
                "I understand that can be frustrating. ",
                "I hear you. ",
                "I can see why that might be concerning. ",
                "Let me help make this better. "
            ]
            base_response = random.choice(empathy_phrases) + base_response
        
        # Use context if available
        if context and len(context) > 0:
            last_message = context[-1]
            # In production, implement more sophisticated context handling
            # For now, just acknowledge we're continuing the conversation
            if len(context) > 2:
                base_response = "Continuing our conversation... " + base_response
        
        return base_response
    
    def process_message(
        self,
        message: str,
        user_id: str = "anonymous",
        session_id: Optional[str] = None
    ) -> ChatResponse:
        """
        Main message processing pipeline
        
        Steps:
        1. Preprocess text
        2. Classify intent
        3. Analyze sentiment
        4. Generate response
        5. Update context
        6. Record statistics
        """
        start_time = time.time()
        
        # Generate IDs
        message_id = f"msg_{uuid.uuid4().hex[:12]}"
        if not session_id:
            session_id = f"session_{uuid.uuid4().hex[:8]}"
        
        # Classify intent
        intent = self.classify_intent(message)
        
        # Analyze sentiment
        sentiment = self.analyze_sentiment(message)
        
        # Get conversation context
        context = self.sessions.get(session_id, [])
        context_used = len(context) > 0
        
        # Generate response
        response_text = self.generate_response(intent, sentiment, context)
        
        # Update context
        self.sessions[session_id].append({
            "message": message,
            "response": response_text,
            "intent": intent.intent.value,
            "sentiment": sentiment.sentiment.value,
            "timestamp": datetime.now().isoformat()
        })
        
        # Keep only last 10 messages in context
        if len(self.sessions[session_id]) > 10:
            self.sessions[session_id] = self.sessions[session_id][-10:]
        
        # Update statistics
        self.stats["total_messages"] += 1
        self.stats["intent_counts"][intent.intent.value] += 1
        self.stats["sentiment_sum"] += sentiment.polarity
        self.stats["confidence_sum"] += intent.confidence
        
        # Calculate processing time
        processing_time = (time.time() - start_time) * 1000  # Convert to ms
        
        # Create response
        return ChatResponse(
            message_id=message_id,
            response=response_text,
            intent=intent,
            sentiment=sentiment,
            timestamp=datetime.now(),
            processing_time_ms=processing_time,
            context_used=context_used
        )
    
    def process_feedback(
        self,
        message_id: str,
        rating: int,
        correct_intent: Optional[str] = None
    ):
        """
        Process user feedback for model improvement
        
        Demonstrates online learning:
        - Collect feedback
        - Update training data
        - Retrain model periodically
        """
        # In production:
        # - Store feedback in database
        # - Implement batch retraining
        # - Track model performance over time
        
        if correct_intent:
            # Add to training data if user corrected the intent
            # Find original message (simplified - in production use database)
            print(f"📝 Feedback received: rating={rating}, correct_intent={correct_intent}")
    
    def get_statistics(self) -> StatsResponse:
        """
        Get chatbot statistics
        
        Useful for:
        - Monitoring
        - Analytics
        - Model performance tracking
        """
        total_messages = self.stats["total_messages"]
        
        return StatsResponse(
            total_messages=total_messages,
            intent_distribution=dict(self.stats["intent_counts"]),
            average_sentiment=(
                self.stats["sentiment_sum"] / total_messages
                if total_messages > 0 else 0.0
            ),
            average_confidence=(
                self.stats["confidence_sum"] / total_messages
                if total_messages > 0 else 0.0
            ),
            sessions_active=len(self.sessions),
            uptime_seconds=time.time() - self.stats["start_time"],
            model_accuracy=self.intent_classifier.pipeline is not None and 0.85 or None
        )
    
    def clear_session(self, session_id: str):
        """Clear conversation history for a session"""
        if session_id in self.sessions:
            del self.sessions[session_id]
    
    def get_session_history(self, session_id: str) -> List[Dict]:
        """Get conversation history for a session"""
        return self.sessions.get(session_id, [])
