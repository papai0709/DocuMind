@echo off
title Document Chatbot Setup

echo ======================================================
echo            Document Chatbot Setup
echo ======================================================
echo.

echo Checking Python installation...
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)
echo Python is installed!

echo.
echo Installing dependencies...
pip install -r requirements/requirements.txt
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Setting up environment file...
if not exist ".env" (
    copy "config\.env.example" ".env"
    echo Created .env file from template
    echo.
    echo IMPORTANT: Edit the .env file and add your OpenAI API key!
    echo Open .env in a text editor and replace 'your_openai_api_key_here' with your actual API key.
    echo Get your API key from: https://platform.openai.com/api-keys
) else (
    echo .env file already exists
)

echo.
echo Creating directories...
if not exist "chroma_db" mkdir chroma_db
if not exist "temp" mkdir temp

echo.
echo Running tests...
python test_setup.py
if %ERRORLEVEL% NEQ 0 (
    echo Some tests failed. Please check the output above.
    pause
    exit /b 1
)

echo.
echo ======================================================
echo                Setup Complete!
echo ======================================================
echo.
echo Next steps:
echo 1. Edit the .env file and add your OpenAI API key
echo 2. Run the application with: streamlit run app.py
echo 3. Upload documents and start chatting!
echo.
echo Press any key to continue...
pause >nul

echo.
set /p choice="Would you like to start the application now? (y/N): "
if /i "%choice%"=="y" (
    echo Starting Document Chatbot...
    streamlit run app.py
)
