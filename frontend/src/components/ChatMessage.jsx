import { Bot, User, Heart, Brain, Clock } from 'lucide-react'

function ChatMessage({ message, getSentimentColor, getIntentColor }) {
  const isBot = message.type === 'bot'
  
  return (
    <div className={`flex items-start gap-3 chat-message ${isBot ? '' : 'flex-row-reverse'}`}>
      {/* Avatar */}
      <div className={`w-10 h-10 rounded-full flex items-center justify-center flex-shrink-0 shadow-lg ${
        isBot 
          ? 'bg-gradient-to-br from-primary-500 to-primary-600' 
          : 'bg-gradient-to-br from-slate-600 to-slate-700'
      }`}>
        {isBot ? (
          <Bot className="w-5 h-5 text-white" />
        ) : (
          <User className="w-5 h-5 text-white" />
        )}
      </div>

      {/* Message Content */}
      <div className={`flex-1 max-w-2xl ${isBot ? '' : 'flex flex-col items-end'}`}>
        <div className={`rounded-2xl p-4 shadow-md ${
          isBot 
            ? 'bg-slate-100 rounded-tl-none' 
            : 'bg-gradient-to-br from-primary-500 to-primary-600 text-white rounded-tr-none'
        } ${message.isError ? 'bg-red-50 text-red-800' : ''}`}>
          <p className="text-sm leading-relaxed whitespace-pre-wrap">
            {message.content}
          </p>
        </div>

        {/* ML Insights (only for bot messages) */}
        {isBot && message.intent && message.sentiment && (
          <div className="mt-2 flex flex-wrap gap-2 text-xs">
            {/* Intent Badge */}
            <div className={`intent-badge flex items-center gap-1 ${getIntentColor(message.intent)}`}>
              <Brain className="w-3 h-3" />
              <span className="font-semibold">{message.intent.intent}</span>
              <span className="opacity-75">
                {(message.intent.confidence * 100).toFixed(0)}%
              </span>
            </div>

            {/* Sentiment Badge */}
            <div className={`intent-badge flex items-center gap-1 border ${
              message.sentiment.sentiment === 'positive' 
                ? 'sentiment-positive' 
                : message.sentiment.sentiment === 'negative'
                ? 'sentiment-negative'
                : 'sentiment-neutral'
            }`}>
              <Heart className="w-3 h-3" />
              <span className="font-semibold capitalize">{message.sentiment.sentiment}</span>
              <span className="opacity-75">
                {message.sentiment.polarity > 0 ? '+' : ''}
                {message.sentiment.polarity.toFixed(2)}
              </span>
            </div>

            {/* Processing Time */}
            {message.processingTime && (
              <div className="intent-badge bg-slate-200 text-slate-700 flex items-center gap-1">
                <Clock className="w-3 h-3" />
                <span>{message.processingTime.toFixed(0)}ms</span>
              </div>
            )}
          </div>
        )}

        {/* Timestamp */}
        <div className={`mt-1 text-xs text-slate-500 ${isBot ? '' : 'text-right'}`}>
          {new Date(message.timestamp).toLocaleTimeString()}
        </div>
      </div>
    </div>
  )
}

export default ChatMessage
