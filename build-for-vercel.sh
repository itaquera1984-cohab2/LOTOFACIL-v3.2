#!/bin/bash

# Lottery Analytics HCC - Build & Deploy Helper Script
# This script helps you prepare the project for Vercel deployment

set -e

echo "🎲 Lottery Analytics HCC - Vercel Deployment Helper"
echo "=================================================="
echo ""

# Step 1: Check Node version
echo "✓ Checking Node.js version..."
node_version=$(node -v)
echo "  Node version: $node_version"
echo ""

# Step 2: Install dependencies
echo "📦 Installing dependencies..."
npm install
echo ""

# Step 3: Build the project
echo "🔨 Building project..."
npm run build
echo ""

# Step 4: Check for required environment variables
echo "🔐 Checking environment variables..."
if [ ! -f .env.local ]; then
  echo "  ⚠️  .env.local not found. Creating from .env.local.example..."
  cp .env.local.example .env.local
  echo "  📝 Remember to update GEMINI_API_KEY in .env.local"
fi
echo ""

# Step 5: Display deployment info
echo "✅ Build successful!"
echo ""
echo "📋 Next steps:"
echo "  1. Update GEMINI_API_KEY in .env.local"
echo "  2. Push to GitHub: git push origin main"
echo "  3. Connect to Vercel: https://vercel.com/import"
echo "  4. Or use Vercel CLI: npm i -g vercel && vercel --prod"
echo ""
echo "📚 See DEPLOY.md for detailed instructions"
