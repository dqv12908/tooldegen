'use client'

import { useState } from 'react'
import { TradeCard } from './TradeCard'

// Mock data for demo
const mockTrades = [
  {
    id: '1',
    token: 'APTOS',
    amount: '1000',
    price: '8.5',
    seller: '0x123...abc',
    sellerRating: 4.8,
    totalTrades: 47
  },
  {
    id: '2', 
    token: 'USDC',
    amount: '5000',
    price: '0.99',
    seller: '0x456...def',
    sellerRating: 4.9,
    totalTrades: 23
  }
]

export function Marketplace() {
  const [trades] = useState(mockTrades)

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <div className="flex justify-between items-center mb-8">
        <h2 className="text-2xl font-bold text-gray-900">
          Active OTC Listings
        </h2>
        <button className="px-4 py-2 bg-primary-500 text-white rounded-lg hover:bg-primary-600 transition-colors">
          Create Listing
        </button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {trades.map((trade) => (
          <TradeCard key={trade.id} trade={trade} />
        ))}
      </div>
    </div>
  )
} 