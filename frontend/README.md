# AI Chatbot Frontend

Modern React frontend with TailwindCSS for the AI Chatbot.

## Features

- 💬 **Real-time Chat Interface** - Smooth, responsive chat experience
- 🎨 **Modern UI** - Beautiful gradient design with TailwindCSS
- 📊 **Live Statistics** - Real-time ML metrics and analytics
- 🎯 **Intent Visualization** - See classified intents with confidence scores
- ❤️ **Sentiment Display** - Visual sentiment analysis results
- ⚡ **Fast Performance** - Optimized with Vite
- 📱 **Responsive Design** - Works on all screen sizes

## Tech Stack

- **React 18** - UI framework
- **Vite** - Build tool and dev server
- **TailwindCSS** - Utility-first CSS framework
- **Axios** - HTTP client
- **Lucide React** - Beautiful icons

## Installation

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start development server:
```bash
npm run dev
```

4. Open browser to `http://localhost:5173`

## Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── Header.jsx          # App header
│   │   ├── ChatMessage.jsx     # Message component
│   │   └── StatsPanel.jsx      # Statistics panel
│   ├── App.jsx                 # Main app component
│   ├── main.jsx                # Entry point
│   └── index.css               # Global styles
├── index.html
├── package.json
├── vite.config.js
├── tailwind.config.js
└── postcss.config.js
```

## Components

### App.jsx
Main application component that manages:
- Message state
- API communication
- Session management
- Statistics loading

### ChatMessage.jsx
Displays individual messages with:
- User/bot avatars
- Message content
- ML insights (intent, sentiment)
- Processing time
- Timestamps

### StatsPanel.jsx
Shows real-time statistics:
- Total messages
- Average sentiment
- Model confidence
- Intent distribution
- Active sessions
- Uptime

### Header.jsx
Application header with:
- Branding
- Stats toggle
- Clear chat button

## Styling

### TailwindCSS Configuration
- Custom color palette (primary blues)
- Custom animations (fade-in, slide-up)
- Responsive breakpoints
- Custom scrollbar styles

### Custom CSS
- Typing indicator animation
- Sentiment color classes
- Intent badge styles
- Smooth transitions

## API Integration

### REST Endpoints
- `POST /api/chat` - Send messages
- `GET /api/stats` - Get statistics
- `DELETE /api/session/{id}` - Clear session

### Proxy Configuration
Vite proxies `/api` requests to `http://localhost:8000`

## Features Explained

### Real-time Chat
- Instant message sending
- Typing indicators
- Auto-scroll to latest message
- Message history

### ML Insights Display
Each bot response shows:
- **Intent Classification** - What the bot understood
- **Confidence Score** - How certain the model is
- **Sentiment Analysis** - Emotional tone detected
- **Processing Time** - Response latency

### Statistics Dashboard
Toggle-able panel showing:
- Message counts
- Sentiment trends
- Confidence metrics
- Intent distribution charts
- Session information

## Customization

### Colors
Edit `tailwind.config.js` to change color scheme:
```js
colors: {
  primary: {
    500: '#0ea5e9', // Change this
  }
}
```

### Messages
Edit response templates in backend `chatbot.py`

### Layout
Modify component styles in respective `.jsx` files

## Building for Production

```bash
npm run build
```

Output will be in `dist/` directory.

Preview production build:
```bash
npm run preview
```

## Environment Variables

Create `.env` file:
```
VITE_API_URL=http://localhost:8000
```

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Performance

- Code splitting with Vite
- Lazy loading components
- Optimized re-renders
- Efficient state management

## Accessibility

- Semantic HTML
- ARIA labels
- Keyboard navigation
- Screen reader friendly

## Future Enhancements

- [ ] Voice input/output
- [ ] Message reactions
- [ ] Export chat history
- [ ] Dark mode
- [ ] Multi-language support
- [ ] File uploads
- [ ] Rich media messages
- [ ] User authentication

## Troubleshooting

### Backend Connection Issues
Ensure backend is running on port 8000:
```bash
cd backend
uvicorn app.main:app --reload
```

### Port Already in Use
Change port in `vite.config.js`:
```js
server: {
  port: 5174, // Change this
}
```

### Build Errors
Clear node_modules and reinstall:
```bash
rm -rf node_modules package-lock.json
npm install
```

## License

MIT
