import { Bot, BarChart3, Trash2 } from 'lucide-react'

function Header({ onToggleStats, onClearChat, showStats }) {
  return (
    <header className="bg-white border-b border-slate-200 shadow-sm">
      <div className="container mx-auto px-4 py-4 max-w-7xl">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-primary-500 to-primary-600 flex items-center justify-center shadow-lg">
              <Bot className="w-7 h-7 text-white" />
            </div>
            <div>
              <h1 className="text-2xl font-bold text-slate-900">
                AI Chatbot
              </h1>
              <p className="text-sm text-slate-600">
                Machine Learning Powered Assistant
              </p>
            </div>
          </div>
          
          <div className="flex items-center gap-3">
            <button
              onClick={onToggleStats}
              className={`px-4 py-2 rounded-lg flex items-center gap-2 font-medium transition-all ${
                showStats
                  ? 'bg-primary-100 text-primary-700 hover:bg-primary-200'
                  : 'bg-slate-100 text-slate-700 hover:bg-slate-200'
              }`}
            >
              <BarChart3 className="w-4 h-4" />
              {showStats ? 'Hide Stats' : 'Show Stats'}
            </button>
            
            <button
              onClick={onClearChat}
              className="px-4 py-2 bg-red-50 text-red-700 rounded-lg hover:bg-red-100 flex items-center gap-2 font-medium transition-all"
            >
              <Trash2 className="w-4 h-4" />
              Clear Chat
            </button>
          </div>
        </div>
      </div>
    </header>
  )
}

export default Header
