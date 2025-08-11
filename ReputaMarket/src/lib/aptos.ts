import { Aptos, AptosConfig, Network } from '@aptos-labs/ts-sdk'

// Initialize Aptos client
const config = new AptosConfig({ 
  network: Network.TESTNET // Use testnet for hackathon
})

export const aptos = new Aptos(config)

// Contract addresses (to be updated after deployment)
export const CONTRACT_ADDRESS = "0x1" // Replace with actual deployed address

// Module names
export const MODULES = {
  PROFILE: `${CONTRACT_ADDRESS}::profile`,
  ESCROW: `${CONTRACT_ADDRESS}::escrow`, 
  MARKETPLACE: `${CONTRACT_ADDRESS}::marketplace`,
}

// Helper functions
export const formatAddress = (address: string): string => {
  if (!address) return ''
  return `${address.slice(0, 6)}...${address.slice(-4)}`
}

export const formatAPT = (amount: number): string => {
  return `${(amount / 100000000).toFixed(2)} APT` // APT has 8 decimals
}

// View functions
export const getUserProfile = async (address: string) => {
  try {
    const result = await aptos.view({
      function: `${MODULES.PROFILE}::get_profile`,
      arguments: [address],
    })
    return result
  } catch (error) {
    console.error('Error fetching profile:', error)
    return null
  }
}

export const getUserRating = async (address: string) => {
  try {
    const result = await aptos.view({
      function: `${MODULES.PROFILE}::get_average_rating`,
      arguments: [address],
    })
    return result[0] as number
  } catch (error) {
    console.error('Error fetching rating:', error)
    return 0
  }
}

export const getTradeInfo = async (tradeAddress: string) => {
  try {
    const result = await aptos.view({
      function: `${MODULES.ESCROW}::get_trade_info`,
      arguments: [tradeAddress],
    })
    return result
  } catch (error) {
    console.error('Error fetching trade info:', error)
    return null
  }
} 