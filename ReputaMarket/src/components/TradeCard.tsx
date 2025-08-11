interface Trade {
  id: string
  token: string
  amount: string
  price: string
  seller: string
  sellerRating: number
  totalTrades: number
}

interface TradeCardProps {
  trade: Trade
}

export function TradeCard({ trade }: TradeCardProps) {
  const totalValue = (parseFloat(trade.amount) * parseFloat(trade.price)).toFixed(2)

  return (
    <div className="bg-white rounded-xl border border-gray-200 p-6 hover:shadow-lg transition-shadow">
      <div className="flex justify-between items-start mb-4">
        <div>
          <h3 className="text-lg font-semibold text-gray-900">
            {trade.token}
          </h3>
          <p className="text-sm text-gray-600">
            {trade.amount} tokens
          </p>
        </div>
        <div className="text-right">
          <p className="text-lg font-bold text-primary-600">
            ${trade.price}
          </p>
          <p className="text-xs text-gray-500">per token</p>
        </div>
      </div>

      <div className="bg-gray-50 rounded-lg p-3 mb-4">
        <div className="flex justify-between text-sm">
          <span className="text-gray-600">Total Value:</span>
          <span className="font-semibold">${totalValue}</span>
        </div>
      </div>

      <div className="flex items-center justify-between mb-4">
        <div>
          <p className="text-sm text-gray-600">Seller</p>
          <p className="font-medium">{trade.seller}</p>
        </div>
        <div className="text-right">
          <div className="flex items-center">
            <span className="text-yellow-400">★</span>
            <span className="ml-1 text-sm font-medium">{trade.sellerRating}</span>
          </div>
          <p className="text-xs text-gray-500">{trade.totalTrades} trades</p>
        </div>
      </div>

      <button className="w-full bg-primary-500 text-white py-2 rounded-lg hover:bg-primary-600 transition-colors">
        Start Trade
      </button>
    </div>
  )
} 