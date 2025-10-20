# AI Chatbot with Machine Learning

A modern, intelligent chatbot application demonstrating various AI/ML concepts including:
- **Natural Language Processing (NLP)** - Text preprocessing and understanding
- **Sentiment Analysis** - Emotion detection in user messages
- **Intent Classification** - Understanding user intentions
- **Context Management** - Maintaining conversation history
- **Response Generation** - AI-powered reply generation

## Features

### AI/ML Capabilities
- 🤖 **Intelligent Conversation** - Context-aware responses
- 😊 **Sentiment Analysis** - Real-time emotion detection
- 🎯 **Intent Recognition** - Classifies user queries into categories
- 📊 **Confidence Scoring** - Shows prediction confidence
- 🧠 **Learning System** - Improves with feedback
- 💬 **Multi-turn Conversations** - Maintains context across messages

### Technical Features
- Modern React frontend with TailwindCSS
- FastAPI backend with async support
- Real-time WebSocket communication
- RESTful API endpoints
- Comprehensive error handling
- Extensible architecture

## Tech Stack

### Backend
- **Python 3.8+**
- **FastAPI** - Modern web framework
- **scikit-learn** - ML models
- **NLTK** - Natural language processing
- **TextBlob** - Sentiment analysis
- **uvicorn** - ASGI server

### Frontend
- **React 18** - UI framework
- **TailwindCSS** - Styling
- **Lucide React** - Icons
- **Axios** - HTTP client

## Project Structure

```
Chaatbot/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application
│   │   ├── models.py            # ML models
│   │   ├── nlp_processor.py     # NLP utilities
│   │   ├── intent_classifier.py # Intent classification
│   │   └── chatbot.py           # Chatbot logic
│   ├── requirements.txt
│   └── README.md
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── components/
│   │   └── styles/
│   ├── package.json
│   └── README.md
└── README.md
```

## Installation

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Download NLTK data:
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
```

5. Start the backend server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

4. Open your browser to `http://localhost:5173`

## Usage

1. Start both backend and frontend servers
2. Open the web interface
3. Type a message to the chatbot
4. View real-time sentiment analysis and intent classification
5. See confidence scores for AI predictions
6. Provide feedback to improve the model

## API Endpoints

### REST API
- `POST /api/chat` - Send a message and get response
- `GET /api/health` - Health check
- `GET /api/stats` - Get chatbot statistics
- `POST /api/feedback` - Submit feedback for learning

### WebSocket
- `ws://localhost:8000/ws` - Real-time chat connection

## ML Models Explained

### 1. Intent Classification
Uses TF-IDF vectorization and Naive Bayes classifier to categorize user intents:
- Greeting
- Question
- Command
- Feedback
- Chitchat

### 2. Sentiment Analysis
Employs TextBlob for polarity and subjectivity analysis:
- **Polarity**: -1 (negative) to +1 (positive)
- **Subjectivity**: 0 (objective) to 1 (subjective)

### 3. NLP Preprocessing
- Tokenization
- Stopword removal
- Lemmatization
- Text normalization

## Future Enhancements

- [ ] Integration with GPT/Claude APIs
- [ ] Voice input/output
- [ ] Multi-language support
- [ ] Advanced context management with transformers
- [ ] User authentication and personalization
- [ ] Conversation analytics dashboard
- [ ] Model fine-tuning interface

## Contributing

Feel free to submit issues and enhancement requests!

## License

MIT License - feel free to use this project for learning and development.
