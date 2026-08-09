#!/bin/bash
# EcoVerify — Project Setup Script
# Run this on Day 1 of the hackathon to initialize the project

set -e

echo "🌿 EcoVerify — Setting up project..."

# Backend setup
echo "📦 Setting up Python backend..."
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn httpx beautifulsoup4 chromadb \
  google-generativeai python-dotenv pydantic slowapi \
  websockets jinja2 lxml
pip freeze > requirements.txt
cd ..

# Frontend setup
echo "🎨 Setting up React frontend..."
npm create vite@latest frontend -- --template react
cd frontend
npm install
npm install chart.js react-chartjs-2 lucide-react
cd ..

# Database init
echo "🗄️ Initializing database..."
sqlite3 ecoverify.db < database/init.sql

# Environment
echo "🔑 Setting up environment..."
if [ ! -f .env ]; then
  cp .env.example .env
  echo "⚠️  Please fill in your API keys in .env"
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "  1. Add your API keys to .env"
echo "  2. Backend: cd backend && source .venv/bin/activate && uvicorn app.main:app --reload"
echo "  3. Frontend: cd frontend && npm run dev"
