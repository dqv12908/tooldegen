// User Profile Types
export interface UserProfile {
  owner: string
  displayName: string
  bio: string
  totalTrades: number
  successfulTrades: number
  totalRating: number
  ratingCount: number
  verified: boolean
  createdAt: number
  averageRating?: number
}

// Trade/Listing Types
export interface Trade {
  id: string
  token: string
  amount: string
  price: string
  seller: string
  sellerRating: number
  totalTrades: number
  totalValue?: string
}

export interface EscrowTrade {
  id: string
  seller: string
  buyer: string
  tokenName: string
  tokenAmount: number
  totalValue: number
  status: TradeStatus
  sellerConfirmed: boolean
  buyerConfirmed: boolean
  expiryTime: number
  createdAt: number
}

export interface Listing {
  id: string
  seller: string
  tokenName: string
  tokenAmount: number
  pricePerToken: number
  totalValue: number
  active: boolean
  createdAt: number
  expiresAt: number
}

// Enums
export enum TradeStatus {
  PENDING = 0,
  CONFIRMED = 1,
  DISPUTED = 2,
  COMPLETED = 3,
  CANCELLED = 4,
}

// Event Types
export interface RatingEvent {
  rater: string
  rated: string
  rating: number
  tradeId: string
}

export interface TradeCreatedEvent {
  tradeId: string
  seller: string
  buyer: string
  tokenName: string
  tokenAmount: number
  totalValue: number
}

// API Response Types
export interface ApiResponse<T> {
  success: boolean
  data?: T
  error?: string
}

// Form Types
export interface CreateProfileForm {
  displayName: string
  bio: string
}

export interface CreateListingForm {
  tokenName: string
  tokenAmount: number
  pricePerToken: number
  durationHours: number
}

export interface RatingForm {
  rating: number
  comment?: string
} 