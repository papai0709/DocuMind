@echo off
title DocuMind - Intelligent Document Chatbot
color 0A

echo.
echo ========================================
echo    DocuMind - Document Chatbot
echo    Windows Portable Launcher
echo ========================================
echo.

REM Navigate to project root (parent directory)
cd /d "%~dp0\.."

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist ".venv" (
    echo 🔨 Creating virtual environment...
    python -m venv .venv
    if %errorlevel% neq 0 (
        echo ❌ Failed to create virtual environment
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo 🔄 Activating virtual environment...
call .venv\Scripts\activate.bat

REM Check if requirements are installed
echo 📦 Checking dependencies...
python -c "import streamlit" >nul 2>&1
if %errorlevel% neq 0 (
    echo 📚 Installing dependencies...
    python -m pip install --upgrade pip
    python -m pip install streamlit flask langchain langchain-openai langchain-community langchain-chroma openai chromadb pypdf2 python-docx python-dotenv tiktoken requests
)

REM Check if configuration exists
if not exist ".env" (
    echo ⚙️ No configuration found
    echo Please run the configuration tool first:
    echo   python easy_config.py
    echo.
    set /p config_choice="Would you like to configure now? (y/n): "
    if /i "%config_choice%"=="y" (
        python easy_config.py
    ) else (
        echo Please configure DocuMind before running
        pause
        exit /b 1
    )
)

REM Start DocuMind
echo.
echo 🚀 Starting DocuMind...
echo 📍 URL: http://localhost:8501
echo 💡 Press Ctrl+C to stop
echo ========================================
echo.

python -m streamlit run src\web\app.py

if %errorlevel% neq 0 (
    echo.
    echo ❌ Failed to start DocuMind
    echo Please check the error messages above
    pause
)

echo.
echo 👋 DocuMind stopped
pause