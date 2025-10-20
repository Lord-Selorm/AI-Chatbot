import { useState, useEffect, useRef } from 'react'
import axios from 'axios'
import { 
  Send, Bot, User, Brain, Heart, MessageCircle, 
  TrendingUp, BarChart3, Sparkles, Trash2, Info 
} from 'lucide-react'
import ChatMessage from './components/ChatMessage'
import StatsPanel from './components/StatsPanel'
import Header from './components/Header'

function App() {
  const [messages, setMessages] = useState([])
  const [inputMessage, setInputMessage] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [stats, setStats] = useState(null)
  const [showStats, setShowStats] = useState(false)
  const [sessionId] = useState(`session_${Date.now()}`)
  const messagesEndRef = useRef(null)
  const inputRef = useRef(null)

  // Auto-scroll to bottom
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  // Load stats periodically
  useEffect(() => {
    loadStats()
    const interval = setInterval(loadStats, 10000) // Every 10 seconds
    return () => clearInterval(interval)
  }, [])

  // Welcome message
  useEffect(() => {
    setMessages([{
      type: 'bot',
      content: "👋 Hello! I'm an AI-powered chatbot with machine learning capabilities. I can understand your intent, analyze sentiment, and provide intelligent responses. Try asking me something!",
      timestamp: new Date().toISOString(),
    }])
  }, [])

  const loadStats = async () => {
    try {
      const response = await axios.get('/api/stats')
      setStats(response.data)
    } catch (error) {
      console.error('Failed to load stats:', error)
    }
  }

  const sendMessage = async (e) => {
    e.preventDefault()
    
    if (!inputMessage.trim() || isLoading) return

    const userMessage = {
      type: 'user',
      content: inputMessage,
      timestamp: new Date().toISOString(),
    }

    setMessages(prev => [...prev, userMessage])
    setInputMessage('')
    setIsLoading(true)

    try {
      const response = await axios.post('/api/chat', {
        message: inputMessage,
        user_id: 'web_user',
        session_id: sessionId,
      })

      const botMessage = {
        type: 'bot',
        content: response.data.response,
        intent: response.data.intent,
        sentiment: response.data.sentiment,
        timestamp: response.data.timestamp,
        processingTime: response.data.processing_time_ms,
        messageId: response.data.message_id,
      }

      setMessages(prev => [...prev, botMessage])
      loadStats() // Refresh stats after message
    } catch (error) {
      console.error('Error sending message:', error)
      
      const errorMessage = {
        type: 'bot',
        content: '❌ Sorry, I encountered an error. Please make sure the backend server is running.',
        timestamp: new Date().toISOString(),
        isError: true,
      }
      
      setMessages(prev => [...prev, errorMessage])
    } finally {
      setIsLoading(false)
      inputRef.current?.focus()
    }
  }

  const clearChat = async () => {
    try {
      await axios.delete(`/api/session/${sessionId}`)
      setMessages([{
        type: 'bot',
        content: "Chat cleared! How can I help you?",
        timestamp: new Date().toISOString(),
      }])
    } catch (error) {
      console.error('Error clearing chat:', error)
    }
  }

  const getSentimentColor = (sentiment) => {
    if (!sentiment) return 'text-gray-500'
    switch (sentiment.sentiment) {
      case 'positive': return 'text-green-600'
      case 'negative': return 'text-red-600'
      default: return 'text-gray-600'
    }
  }

  const getIntentColor = (intent) => {
    if (!intent) return 'bg-gray-100 text-gray-800'
    const colors = {
      greeting: 'bg-blue-100 text-blue-800',
      question: 'bg-purple-100 text-purple-800',
      command: 'bg-orange-100 text-orange-800',
      feedback: 'bg-green-100 text-green-800',
      chitchat: 'bg-pink-100 text-pink-800',
      farewell: 'bg-indigo-100 text-indigo-800',
    }
    return colors[intent.intent] || 'bg-gray-100 text-gray-800'
  }

  return (
    <div className="min-h-screen flex flex-col">
      <Header 
        onToggleStats={() => setShowStats(!showStats)}
        onClearChat={clearChat}
        showStats={showStats}
      />

      <div className="flex-1 container mx-auto px-4 py-6 flex gap-6 max-w-7xl">
        {/* Main Chat Area */}
        <div className="flex-1 flex flex-col bg-white rounded-2xl shadow-xl overflow-hidden">
          {/* Messages Area */}
          <div className="flex-1 overflow-y-auto p-6 space-y-4 scrollbar-thin">
            {messages.map((message, index) => (
              <ChatMessage
                key={index}
                message={message}
                getSentimentColor={getSentimentColor}
                getIntentColor={getIntentColor}
              />
            ))}
            
            {isLoading && (
              <div className="flex items-start gap-3 chat-message">
                <div className="w-10 h-10 rounded-full bg-gradient-to-br from-primary-500 to-primary-600 flex items-center justify-center flex-shrink-0 shadow-lg">
                  <Bot className="w-5 h-5 text-white" />
                </div>
                <div className="flex-1 bg-slate-100 rounded-2xl rounded-tl-none p-4">
                  <div className="typing-indicator flex gap-1">
                    <span className="w-2 h-2 bg-slate-400 rounded-full"></span>
                    <span className="w-2 h-2 bg-slate-400 rounded-full"></span>
                    <span className="w-2 h-2 bg-slate-400 rounded-full"></span>
                  </div>
                </div>
              </div>
            )}
            
            <div ref={messagesEndRef} />
          </div>

          {/* Input Area */}
          <div className="border-t border-slate-200 p-4 bg-slate-50">
            <form onSubmit={sendMessage} className="flex gap-3">
              <input
                ref={inputRef}
                type="text"
                value={inputMessage}
                onChange={(e) => setInputMessage(e.target.value)}
                placeholder="Type your message..."
                className="flex-1 px-4 py-3 rounded-xl border border-slate-300 focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all"
                disabled={isLoading}
              />
              <button
                type="submit"
                disabled={isLoading || !inputMessage.trim()}
                className="px-6 py-3 bg-gradient-to-r from-primary-500 to-primary-600 text-white rounded-xl hover:from-primary-600 hover:to-primary-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all shadow-lg hover:shadow-xl flex items-center gap-2 font-medium"
              >
                <Send className="w-5 h-5" />
                Send
              </button>
            </form>
            
            <div className="mt-3 flex items-center justify-center gap-4 text-xs text-slate-500">
              <div className="flex items-center gap-1">
                <Brain className="w-3 h-3" />
                <span>Intent Classification</span>
              </div>
              <div className="flex items-center gap-1">
                <Heart className="w-3 h-3" />
                <span>Sentiment Analysis</span>
              </div>
              <div className="flex items-center gap-1">
                <Sparkles className="w-3 h-3" />
                <span>ML Powered</span>
              </div>
            </div>
          </div>
        </div>

        {/* Stats Panel */}
        {showStats && stats && (
          <StatsPanel stats={stats} />
        )}
      </div>

      {/* Info Banner */}
      <div className="bg-primary-50 border-t border-primary-100 py-3">
        <div className="container mx-auto px-4 max-w-7xl">
          <div className="flex items-center justify-center gap-2 text-sm text-primary-800">
            <Info className="w-4 h-4" />
            <span>
              This chatbot demonstrates <strong>AI/ML concepts</strong> including NLP, 
              intent classification, and sentiment analysis
            </span>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
