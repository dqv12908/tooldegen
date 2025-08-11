export function Hero() {
  return (
    <div className="bg-gradient-to-br from-primary-50 to-primary-100 py-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
        <h1 className="text-4xl font-bold text-gray-900 mb-4">
          Safe OTC Trading on Aptos
        </h1>
        <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
          Trade tokens safely with escrow protection and build your reputation as a trusted trader
        </p>
        <div className="flex justify-center space-x-4">
          <button className="px-6 py-3 bg-primary-500 text-white rounded-lg hover:bg-primary-600 transition-colors">
            Create Listing
          </button>
          <button className="px-6 py-3 border border-primary-500 text-primary-500 rounded-lg hover:bg-primary-50 transition-colors">
            Browse Trades
          </button>
        </div>
      </div>
    </div>
  )
} 