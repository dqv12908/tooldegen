'use client'

import { useWallet } from '@aptos-labs/wallet-adapter-react'
import { WalletSelector } from './WalletSelector'

export function Navbar() {
  const { connected, account } = useWallet()

  return (
    <nav className="bg-white shadow-sm border-b">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          <div className="flex items-center">
            <h1 className="text-xl font-bold text-gray-900">
              Reputa Market
            </h1>
          </div>
          
          <div className="flex items-center space-x-4">
            {connected && account && (
              <span className="text-sm text-gray-600">
                {account.address.slice(0, 8)}...
              </span>
            )}
            <WalletSelector />
          </div>
        </div>
      </div>
    </nav>
  )
} 