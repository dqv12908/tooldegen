# Reputa Market - Aptos MVP

A decentralized OTC trading platform with reputation system built on Aptos blockchain.

## 🚀 Features

- **Wallet Integration**: Connect with Petra wallet
- **User Profiles**: Persistent reputation and trading history
- **Escrow System**: Secure OTC trading with smart contract escrow
- **Reputation Engine**: Rating system for building trust
- **Marketplace**: Browse and create OTC listings

## 🛠 Tech Stack

- **Frontend**: Next.js 14, TypeScript, Tailwind CSS
- **Blockchain**: Aptos (Move smart contracts)
- **Wallet**: Petra Wallet integration
- **Deployment**: Vercel (frontend), Aptos Testnet (contracts)

## 📋 Prerequisites

- Node.js 18+
- Aptos CLI
- Petra Wallet browser extension

## 🔧 Setup

1. **Clone and install dependencies**:
```bash
git clone <repo>
cd reputa-market-aptos
npm install
```

2. **Compile Move contracts**:
```bash
npm run move:build
```

3. **Deploy contracts to testnet**:
```bash
# First time setup
aptos init --network testnet

# Deploy contracts
npm run move:publish
```

4. **Update contract addresses**:
- Copy deployed contract address
- Update `CONTRACT_ADDRESS` in `src/lib/aptos.ts`

5. **Run development server**:
```bash
npm run dev
```

## 📁 Project Structure

```
├── src/
│   ├── app/                 # Next.js app router
│   ├── components/          # React components
│   ├── lib/                 # Utilities and configurations
│   └── types/               # TypeScript definitions
├── move/                    # Move smart contracts
│   ├── sources/             # Contract source files
│   └── Move.toml            # Move configuration
└── README.md
```

## 🔐 Smart Contracts

- **Profile Module**: User profiles and reputation
- **Escrow Module**: Secure OTC trading
- **Marketplace Module**: Listing management

## 🚀 Deployment

1. **Frontend** (Vercel):
```bash
npm run build
# Deploy to Vercel or your preferred platform
```

2. **Contracts** (Aptos Testnet):
```bash
npm run move:publish
```

## 🧪 Testing

```bash
# Test Move contracts
npm run move:test

# Run frontend
npm run dev
```

## 🎯 MVP Scope

For the hackathon MVP, we focus on:
- ✅ Basic wallet connection
- ✅ Profile creation and management
- ✅ Simple marketplace listings
- ✅ Basic escrow functionality
- ✅ Rating system

## 🔮 Future Enhancements

- Multi-token support
- Advanced dispute resolution
- DAO governance
- Cross-chain reputation
- Mobile app

## 📝 License

MIT License

## 👥 Team

Built for Aptos Hackathon 