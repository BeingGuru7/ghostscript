#!/bin/bash

# GhostScript - Development Setup Script

echo "🚀 Setting up GhostScript development environment..."

# Check prerequisites
command -v python3 >/dev/null 2>&1 || { echo "❌ Python 3 is required but not installed."; exit 1; }
command -v node >/dev/null 2>&1 || { echo "❌ Node.js is required but not installed."; exit 1; }
command -v mongod >/dev/null 2>&1 || { echo "⚠️ MongoDB not found. Please install MongoDB or use Docker."; }

# Backend setup
echo "📦 Setting up backend..."
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env if not exists
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✅ Created backend/.env (please update with your settings)"
fi

cd ..

# Frontend setup
echo "🎨 Setting up frontend..."
cd frontend

# Install dependencies
npm install

# Create .env if not exists
if [ ! -f .env ]; then
    echo "VITE_API_URL=http://localhost:5000" > .env
    echo "✅ Created frontend/.env"
fi

cd ..

echo "✅ Setup complete!"
echo ""
echo "To start the application:"
echo "1. Start MongoDB: mongod (or use Docker)"
echo "2. Start backend: cd backend && source venv/bin/activate && python app.py"
echo "3. Start frontend: cd frontend && npm run dev"
echo ""
echo "Or use Docker: docker-compose up"
