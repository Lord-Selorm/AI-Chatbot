import { MessageCircle, TrendingUp, Target, Activity, Clock } from 'lucide-react'

function StatsPanel({ stats }) {
  const formatUptime = (seconds) => {
    const hours = Math.floor(seconds / 3600)
    const minutes = Math.floor((seconds % 3600) / 60)
    return `${hours}h ${minutes}m`
  }

  const getTopIntent = () => {
    if (!stats.intent_distribution) return 'N/A'
    const entries = Object.entries(stats.intent_distribution)
    if (entries.length === 0) return 'N/A'
    const sorted = entries.sort((a, b) => b[1] - a[1])
    return sorted[0][0]
  }

  return (
    <div className="w-80 bg-white rounded-2xl shadow-xl p-6 space-y-6 animate-slide-up">
      <div>
        <h2 className="text-xl font-bold text-slate-900 mb-1">
          Statistics
        </h2>
        <p className="text-sm text-slate-600">
          Real-time ML metrics
        </p>
      </div>

      {/* Key Metrics */}
      <div className="space-y-4">
        {/* Total Messages */}
        <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-xl p-4">
          <div className="flex items-center justify-between mb-2">
            <span className="text-sm font-medium text-blue-900">
              Total Messages
            </span>
            <MessageCircle className="w-5 h-5 text-blue-600" />
          </div>
          <div className="text-2xl font-bold text-blue-900">
            {stats.total_messages}
          </div>
        </div>

        {/* Average Sentiment */}
        <div className="bg-gradient-to-br from-green-50 to-green-100 rounded-xl p-4">
          <div className="flex items-center justify-between mb-2">
            <span className="text-sm font-medium text-green-900">
              Avg Sentiment
            </span>
            <TrendingUp className="w-5 h-5 text-green-600" />
          </div>
          <div className="text-2xl font-bold text-green-900">
            {stats.average_sentiment > 0 ? '+' : ''}
            {stats.average_sentiment.toFixed(2)}
          </div>
          <div className="mt-1 text-xs text-green-700">
            {stats.average_sentiment > 0.1 ? '😊 Positive' : 
             stats.average_sentiment < -0.1 ? '😔 Negative' : 
             '😐 Neutral'}
          </div>
        </div>

        {/* Average Confidence */}
        <div className="bg-gradient-to-br from-purple-50 to-purple-100 rounded-xl p-4">
          <div className="flex items-center justify-between mb-2">
            <span className="text-sm font-medium text-purple-900">
              Avg Confidence
            </span>
            <Target className="w-5 h-5 text-purple-600" />
          </div>
          <div className="text-2xl font-bold text-purple-900">
            {(stats.average_confidence * 100).toFixed(0)}%
          </div>
          <div className="mt-2 bg-purple-200 rounded-full h-2 overflow-hidden">
            <div 
              className="bg-purple-600 h-full transition-all duration-500"
              style={{ width: `${stats.average_confidence * 100}%` }}
            />
          </div>
        </div>

        {/* Active Sessions */}
        <div className="bg-gradient-to-br from-orange-50 to-orange-100 rounded-xl p-4">
          <div className="flex items-center justify-between mb-2">
            <span className="text-sm font-medium text-orange-900">
              Active Sessions
            </span>
            <Activity className="w-5 h-5 text-orange-600" />
          </div>
          <div className="text-2xl font-bold text-orange-900">
            {stats.sessions_active}
          </div>
        </div>

        {/* Uptime */}
        <div className="bg-gradient-to-br from-slate-50 to-slate-100 rounded-xl p-4">
          <div className="flex items-center justify-between mb-2">
            <span className="text-sm font-medium text-slate-900">
              Uptime
            </span>
            <Clock className="w-5 h-5 text-slate-600" />
          </div>
          <div className="text-2xl font-bold text-slate-900">
            {formatUptime(stats.uptime_seconds)}
          </div>
        </div>
      </div>

      {/* Intent Distribution */}
      {stats.intent_distribution && Object.keys(stats.intent_distribution).length > 0 && (
        <div>
          <h3 className="text-sm font-semibold text-slate-900 mb-3">
            Intent Distribution
          </h3>
          <div className="space-y-2">
            {Object.entries(stats.intent_distribution)
              .sort((a, b) => b[1] - a[1])
              .map(([intent, count]) => {
                const percentage = (count / stats.total_messages) * 100
                return (
                  <div key={intent} className="space-y-1">
                    <div className="flex items-center justify-between text-xs">
                      <span className="font-medium text-slate-700 capitalize">
                        {intent}
                      </span>
                      <span className="text-slate-600">
                        {count} ({percentage.toFixed(0)}%)
                      </span>
                    </div>
                    <div className="bg-slate-200 rounded-full h-1.5 overflow-hidden">
                      <div 
                        className="bg-primary-500 h-full transition-all duration-500"
                        style={{ width: `${percentage}%` }}
                      />
                    </div>
                  </div>
                )
              })}
          </div>
        </div>
      )}

      {/* Model Info */}
      {stats.model_accuracy && (
        <div className="pt-4 border-t border-slate-200">
          <div className="text-xs text-slate-600 space-y-1">
            <div className="flex justify-between">
              <span>Model Accuracy:</span>
              <span className="font-semibold text-slate-900">
                {(stats.model_accuracy * 100).toFixed(1)}%
              </span>
            </div>
            <div className="flex justify-between">
              <span>Top Intent:</span>
              <span className="font-semibold text-slate-900 capitalize">
                {getTopIntent()}
              </span>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

export default StatsPanel
