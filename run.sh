#!/bin/bash

# PDF to Text Converter - Run Script

echo "🚀 Starting PDF to Text Converter..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -q -r requirements.txt

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  Warning: .env file not found!"
    echo "📝 Creating .env from .env.example..."
    cp .env.example .env
    echo "⚠️  Please edit .env file and add your TYPHOON_API_KEY"
    echo ""
fi

# Start the server
echo "✅ Starting server on http://localhost:8000"
echo "📖 Press Ctrl+C to stop the server"
echo ""
python app.py
