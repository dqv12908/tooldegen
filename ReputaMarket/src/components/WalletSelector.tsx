'use client'

import { useWallet } from '@aptos-labs/wallet-adapter-react'

export function WalletSelector() {
  const { connect, disconnect, connected, wallets } = useWallet()

  if (connected) {
    return (
      <button
        onClick={disconnect}
        className="px-4 py-2 bg-red-500 text-white rounded-lg hover:bg-red-600 transition-colors"
      >
        Disconnect
      </button>
    )
  }

  return (
    <div className="flex gap-2">
      {wallets?.map((wallet) => (
        <button
          key={wallet.name}
          onClick={() => connect(wallet.name)}
          className="px-4 py-2 bg-primary-500 text-white rounded-lg hover:bg-primary-600 transition-colors"
        >
          Connect {wallet.name}
        </button>
      ))}
    </div>
  )
} 