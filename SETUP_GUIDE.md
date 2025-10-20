# AI Chatbot - Complete Setup Guide

This guide will help you set up and run the AI Chatbot application from scratch.

## Prerequisites

### Required Software
- **Python 3.8+** - [Download](https://www.python.org/downloads/)
- **Node.js 16+** - [Download](https://nodejs.org/)
- **npm** (comes with Node.js)

### Check Installations
```bash
python --version
node --version
npm --version
```

## Step-by-Step Setup

### 1. Backend Setup

#### Windows

1. Open PowerShell or Command Prompt
2. Navigate to the backend directory:
```powershell
cd C:\Users\DEVICES\Desktop\Chaatbot\backend
```

3. Create a virtual environment:
```powershell
python -m venv venv
```

4. Activate the virtual environment:
```powershell
.\venv\Scripts\activate
```

5. Install Python dependencies:
```powershell
pip install -r requirements.txt
```

6. Download NLTK data:
```powershell
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"
```

7. Start the backend server:
```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
🚀 Starting AI Chatbot API...
📚 Loading ML models...
✅ Ready to chat!
```

#### macOS/Linux

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Frontend Setup

#### Open a NEW terminal/PowerShell window

1. Navigate to the frontend directory:
```powershell
cd C:\Users\DEVICES\Desktop\Chaatbot\frontend
```

2. Install Node.js dependencies:
```powershell
npm install
```

This will install:
- React
- Vite
- TailwindCSS
- Axios
- Lucide React (icons)

3. Start the development server:
```powershell
npm run dev
```

You should see:
```
VITE v5.0.8  ready in 500 ms

➜  Local:   http://localhost:5173/
➜  Network: use --host to expose
```

### 3. Access the Application

1. Open your web browser
2. Go to: `http://localhost:5173`
3. You should see the AI Chatbot interface!

## Testing the Application

### Test the Backend API

Open a new terminal and test the API:

```powershell
# Health check
curl http://localhost:8000/api/health

# Send a test message
curl -X POST http://localhost:8000/api/chat -H "Content-Type: application/json" -d "{\"message\": \"Hello!\", \"user_id\": \"test\"}"
```

Or visit the API documentation:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Test the Frontend

1. Type "Hello!" in the chat
2. You should see:
   - Bot response
   - Intent classification (e.g., "greeting")
   - Sentiment analysis (e.g., "positive")
   - Confidence scores

3. Click "Show Stats" to see:
   - Total messages
   - Average sentiment
   - Intent distribution
   - Active sessions

## Common Issues & Solutions

### Issue: Port Already in Use

**Backend (Port 8000)**
```powershell
# Find process using port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F
```

**Frontend (Port 5173)**
```powershell
# Find process using port 5173
netstat -ano | findstr :5173

# Kill the process
taskkill /PID <PID> /F
```

### Issue: NLTK Data Not Found

```powershell
python -c "import nltk; nltk.download('all')"
```

### Issue: Module Not Found

**Backend:**
```powershell
cd backend
.\venv\Scripts\activate
pip install -r requirements.txt --force-reinstall
```

**Frontend:**
```powershell
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Issue: CORS Errors

Make sure:
1. Backend is running on port 8000
2. Frontend is running on port 5173
3. Check `backend/app/main.py` CORS settings

### Issue: Virtual Environment Not Activating

**Windows:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then try activating again.

## Project Structure

```
Chaatbot/
├── backend/                 # Python FastAPI backend
│   ├── app/
│   │   ├── main.py         # API endpoints
│   │   ├── chatbot.py      # Chatbot logic
│   │   ├── intent_classifier.py  # ML model
│   │   ├── nlp_processor.py      # NLP utilities
│   │   └── models.py       # Data models
│   ├── requirements.txt    # Python dependencies
│   └── README.md
├── frontend/               # React frontend
│   ├── src/
│   │   ├── App.jsx        # Main component
│   │   ├── components/    # UI components
│   │   └── index.css      # Styles
│   ├── package.json       # Node dependencies
│   └── README.md
└── README.md              # Main documentation
```

## Development Workflow

### Making Changes

**Backend Changes:**
1. Edit files in `backend/app/`
2. Server auto-reloads (--reload flag)
3. Test at `http://localhost:8000/docs`

**Frontend Changes:**
1. Edit files in `frontend/src/`
2. Vite auto-reloads
3. See changes instantly in browser

### Adding New Features

**New Intent:**
1. Add training data in `intent_classifier.py`
2. Add response template in `chatbot.py`
3. Update `IntentType` enum in `models.py`

**New UI Component:**
1. Create component in `frontend/src/components/`
2. Import in `App.jsx`
3. Style with TailwindCSS

## Production Deployment

### Backend

```bash
# Install production server
pip install gunicorn

# Run with gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Frontend

```bash
cd frontend
npm run build
# Deploy 'dist' folder to hosting service
```

## Next Steps

1. **Try Different Messages:**
   - "What can you do?"
   - "Tell me a joke"
   - "Thank you"
   - "Goodbye"

2. **Explore ML Features:**
   - Watch intent classification
   - Observe sentiment changes
   - Check confidence scores

3. **View Statistics:**
   - Click "Show Stats"
   - Monitor real-time metrics
   - See intent distribution

4. **Customize:**
   - Add your own intents
   - Modify response templates
   - Change UI colors

## Learning Resources

### Machine Learning Concepts
- **Intent Classification:** Understanding user goals
- **Sentiment Analysis:** Detecting emotions
- **NLP:** Processing natural language
- **TF-IDF:** Text feature extraction
- **Naive Bayes:** Probabilistic classification

### Technologies Used
- **FastAPI:** Modern Python web framework
- **scikit-learn:** ML library
- **NLTK:** Natural language toolkit
- **React:** UI framework
- **TailwindCSS:** Utility-first CSS

## Support

If you encounter issues:
1. Check this guide
2. Review error messages
3. Check API docs at `/docs`
4. Verify both servers are running

## Success Checklist

- [ ] Python 3.8+ installed
- [ ] Node.js 16+ installed
- [ ] Backend dependencies installed
- [ ] NLTK data downloaded
- [ ] Frontend dependencies installed
- [ ] Backend running on port 8000
- [ ] Frontend running on port 5173
- [ ] Can send messages in chat
- [ ] See ML insights (intent, sentiment)
- [ ] Stats panel working

Congratulations! Your AI Chatbot is now running! 🎉
