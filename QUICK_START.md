# Quick Start Guide

Get the AI Chatbot running in 5 minutes!

## Prerequisites
- Python 3.8+
- Node.js 16+

## Quick Setup

### 1. Backend (Terminal 1)

```powershell
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"

# Start server
uvicorn app.main:app --reload
```

### 2. Frontend (Terminal 2)

```powershell
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

### 3. Open Browser

Go to: **http://localhost:5173**

## Test It!

Try these messages:
- "Hello!"
- "What can you do?"
- "Thank you"
- "Tell me a joke"

## View ML Insights

Each response shows:
- 🎯 **Intent** (what you meant)
- ❤️ **Sentiment** (emotional tone)
- 📊 **Confidence** (model certainty)

Click **"Show Stats"** to see analytics!

## Troubleshooting

### Backend won't start?
```powershell
# Check Python version
python --version  # Should be 3.8+

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Frontend won't start?
```powershell
# Check Node version
node --version  # Should be 16+

# Clear and reinstall
rm -rf node_modules
npm install
```

### Can't connect?
- Backend should be on: http://localhost:8000
- Frontend should be on: http://localhost:5173
- Check both terminals for errors

## Next Steps

1. Read `README.md` for full documentation
2. Check `ML_CONCEPTS.md` to understand the AI
3. See `SETUP_GUIDE.md` for detailed instructions

## Features to Explore

- 💬 Real-time chat
- 🤖 AI-powered responses
- 📊 Live statistics
- 🎯 Intent classification
- ❤️ Sentiment analysis
- 🧠 Machine learning insights

Enjoy your AI Chatbot! 🚀
