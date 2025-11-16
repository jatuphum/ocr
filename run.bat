@echo off
REM PDF to Text Converter - Run Script for Windows

echo 🚀 Starting PDF to Text Converter...
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
pip install -q -r requirements.txt

REM Check if .env file exists
if not exist ".env" (
    echo ⚠️  Warning: .env file not found!
    echo 📝 Creating .env from .env.example...
    copy .env.example .env
    echo ⚠️  Please edit .env file and add your TYPHOON_API_KEY
    echo.
)

REM Start the server
echo ✅ Starting server on http://localhost:8000
echo 📖 Press Ctrl+C to stop the server
echo.
python app.py
