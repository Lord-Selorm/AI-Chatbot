# AI Chatbot Backend

FastAPI backend with Machine Learning capabilities.

## Features

### Machine Learning Models

1. **Intent Classification**
   - Algorithm: Multinomial Naive Bayes
   - Features: TF-IDF vectorization
   - Classes: greeting, question, command, feedback, chitchat, farewell
   - Accuracy: ~85%

2. **Sentiment Analysis**
   - Library: TextBlob
   - Metrics: Polarity (-1 to +1), Subjectivity (0 to 1)
   - Categories: Positive, Negative, Neutral

3. **NLP Processing**
   - Tokenization (NLTK)
   - Stopword removal
   - Lemmatization
   - Text normalization

## API Endpoints

### REST API

- `GET /` - API information
- `GET /api/health` - Health check
- `POST /api/chat` - Send message and get response
- `POST /api/feedback` - Submit feedback
- `GET /api/stats` - Get statistics
- `DELETE /api/session/{session_id}` - Clear session

### WebSocket

- `ws://localhost:8000/ws` - Real-time chat

## Installation

1. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Download NLTK data:
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"
```

## Running

Start the server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API docs available at: http://localhost:8000/docs

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app
│   ├── models.py            # Pydantic models
│   ├── chatbot.py           # Main chatbot logic
│   ├── intent_classifier.py # ML intent classifier
│   └── nlp_processor.py     # NLP utilities
├── requirements.txt
└── README.md
```

## ML Model Details

### Intent Classification Pipeline

1. **Text Preprocessing**
   - Lowercase conversion
   - URL/email removal
   - Tokenization

2. **Feature Extraction**
   - TF-IDF vectorization
   - Unigrams and bigrams
   - Max 1000 features

3. **Classification**
   - Multinomial Naive Bayes
   - Alpha smoothing: 0.1
   - Returns probabilities for all classes

### Training Data

- 80+ labeled examples
- Balanced across 6 intent classes
- Expandable through feedback system

### Model Performance

- Training accuracy: ~85%
- Real-time inference: <50ms
- Confidence scores provided
- Online learning capable

## Extending the Chatbot

### Adding New Intents

1. Add training examples in `intent_classifier.py`
2. Add response templates in `chatbot.py`
3. Update `IntentType` enum in `models.py`
4. Retrain model

### Improving Accuracy

- Add more training data
- Implement cross-validation
- Try different algorithms (SVM, Random Forest)
- Use word embeddings (Word2Vec, GloVe)
- Fine-tune hyperparameters

### Advanced Features

- Integrate GPT/Claude APIs
- Add entity extraction (spaCy)
- Implement dialogue management
- Add multi-language support
- Create custom embeddings

## Testing

Test the API:
```bash
curl -X POST "http://localhost:8000/api/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello!", "user_id": "test_user"}'
```

## Environment Variables

Create `.env` file:
```
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=True
```

## License

MIT
