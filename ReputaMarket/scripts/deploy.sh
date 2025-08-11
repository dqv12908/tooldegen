#!/bin/bash

echo "🚀 Deploying Reputa Market to Aptos Testnet..."

# Check if Aptos CLI is installed
if ! command -v aptos &> /dev/null; then
    echo "❌ Aptos CLI is not installed. Please install it first."
    echo "Visit: https://aptos.dev/tools/aptos-cli/"
    exit 1
fi

# Initialize Aptos profile if not exists
if [ ! -d ".aptos" ]; then
    echo "📝 Initializing Aptos profile..."
    aptos init --network testnet
fi

# Build contracts
echo "🔨 Building Move contracts..."
cd move && aptos move compile

if [ $? -ne 0 ]; then
    echo "❌ Build failed!"
    exit 1
fi

# Deploy contracts
echo "📦 Deploying contracts..."
aptos move publish --assume-yes

if [ $? -eq 0 ]; then
    echo "✅ Deployment successful!"
    echo "📋 Next steps:"
    echo "1. Copy the contract address from the output above"
    echo "2. Update CONTRACT_ADDRESS in src/lib/aptos.ts"
    echo "3. Run 'npm run dev' to start the frontend"
else
    echo "❌ Deployment failed!"
    exit 1
fi 