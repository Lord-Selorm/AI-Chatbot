"""
FastAPI Backend for AI Chatbot
Demonstrates AI/ML concepts including NLP, sentiment analysis, and intent classification
"""

from fastapi import FastAPI, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime
import json

from .chatbot import AIChat bot
from .models import ChatMessage, ChatResponse, FeedbackRequest, StatsResponse

# Initialize FastAPI app
app = FastAPI(
    title="AI Chatbot API",
    description="Intelligent chatbot with ML-powered features",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize chatbot
chatbot = AIChatbot()

# Store active WebSocket connections
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def send_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)

manager = ConnectionManager()


@app.on_event("startup")
async def startup_event():
    """Initialize ML models on startup"""
    print("🚀 Starting AI Chatbot API...")
    print("📚 Loading ML models...")
    chatbot.initialize()
    print("✅ Ready to chat!")


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "AI Chatbot API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "models_loaded": chatbot.is_initialized()
    }


@app.post("/api/chat", response_model=ChatResponse)
async def chat(message: ChatMessage):
    """
    Process a chat message and return AI response
    
    Demonstrates:
    - Intent classification
    - Sentiment analysis
    - Context-aware response generation
    """
    try:
        response = chatbot.process_message(
            message.message,
            message.user_id,
            message.session_id
        )
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/feedback")
async def submit_feedback(feedback: FeedbackRequest):
    """
    Submit feedback for model improvement
    
    Demonstrates:
    - Online learning
    - Model adaptation
    """
    try:
        chatbot.process_feedback(
            feedback.message_id,
            feedback.rating,
            feedback.correct_intent
        )
        return {"status": "success", "message": "Feedback recorded"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/stats", response_model=StatsResponse)
async def get_stats():
    """
    Get chatbot statistics
    
    Returns:
    - Total messages processed
    - Intent distribution
    - Average sentiment
    - Model accuracy metrics
    """
    try:
        stats = chatbot.get_statistics()
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """
    WebSocket endpoint for real-time chat
    
    Provides:
    - Real-time bidirectional communication
    - Streaming responses
    - Live sentiment analysis
    """
    await manager.connect(websocket)
    session_id = f"ws_{datetime.now().timestamp()}"
    
    try:
        while True:
            # Receive message from client
            data = await websocket.receive_text()
            message_data = json.loads(data)
            
            # Process message
            response = chatbot.process_message(
                message_data.get("message", ""),
                message_data.get("user_id", "anonymous"),
                session_id
            )
            
            # Send response back
            await manager.send_message(
                json.dumps(response.dict()),
                websocket
            )
            
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        print(f"WebSocket disconnected: {session_id}")
    except Exception as e:
        print(f"WebSocket error: {str(e)}")
        manager.disconnect(websocket)


@app.delete("/api/session/{session_id}")
async def clear_session(session_id: str):
    """Clear conversation history for a session"""
    try:
        chatbot.clear_session(session_id)
        return {"status": "success", "message": "Session cleared"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
